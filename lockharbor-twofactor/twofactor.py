import argparse, json, os, sys
def parser():
    ap=argparse.ArgumentParser(); ap.add_argument("--dir",default="lockharbor-data"); ap.add_argument("--json",action="store_true"); return ap
def save(d,name,obj):
    os.makedirs(d,exist_ok=True); p=os.path.join(d,name)
    with open(p,"w") as f: json.dump(obj,f,indent=2)
    print(json.dumps(obj,indent=2)); return obj
def finding(sev,title,detail,fix): return {"severity":sev,"title":title,"detail":detail,"fix":fix}

# twofactor
import json
EXAMPLE=[{"name":"Primary Mail","kind":"email","two_factor":"none"},{"name":"Bank","kind":"finance","two_factor":"sms"},{"name":"Code Host","kind":"work","two_factor":"passkey"}]
RANK={"passkey":4,"security_key":4,"app":3,"authenticator":3,"sms":1,"email_code":1,"none":0}
WHERE={"email":"Account security settings, then two step verification or passkeys.","finance":"Profile or security center, then sign in security.","social":"Settings, accounts center, password and security.","work":"Profile settings, password and authentication.","commerce":"Account settings, login and security."}
def audit(accounts):
    rows=[]; findings=[]
    for acc in accounts:
        method=str(acc.get("two_factor") or "none").lower(); rank=RANK.get(method,0)
        status="strong" if rank>=3 else "weak, SMS or email codes can be intercepted" if rank==1 else "missing"
        rows.append({"name":acc["name"],"kind":acc.get("kind"),"method":method,"status":status,"where":WHERE.get(acc.get("kind"),"Account settings, then security or sign in.")})
        if rank<3: findings.append(finding("high" if acc.get("kind") in ("email","finance") else "medium",f"{acc['name']} needs a stronger second lock",f"Current method: {method}.","Add a passkey or authenticator app, and save the recovery codes offline."))
    return {"accounts":rows,"strong":sum(1 for r in rows if r["status"]=="strong"),"total":len(rows),"findings":findings}
if __name__=="__main__":
    ap=parser(); ap.add_argument("--accounts"); ap.add_argument("--example",action="store_true"); a=ap.parse_args()
    accounts=EXAMPLE if a.example or not a.accounts else json.load(open(a.accounts)); save(a.dir,"twofactor.json",audit(accounts))
