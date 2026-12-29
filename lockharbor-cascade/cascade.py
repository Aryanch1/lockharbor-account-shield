import argparse, json, os, sys
def parser():
    ap=argparse.ArgumentParser(); ap.add_argument("--dir",default="lockharbor-data"); ap.add_argument("--json",action="store_true"); return ap
def save(d,name,obj):
    os.makedirs(d,exist_ok=True); p=os.path.join(d,name)
    with open(p,"w") as f: json.dump(obj,f,indent=2)
    print(json.dumps(obj,indent=2)); return obj
def finding(sev,title,detail,fix): return {"severity":sev,"title":title,"detail":detail,"fix":fix}

# cascade
import json
EXAMPLE=[{"name":"Primary Mail","kind":"email","password_group":"blue","two_factor":"none","reset_via":"phone"},
{"name":"Bank","kind":"finance","password_group":"blue","two_factor":"sms","reset_via":"email"},
{"name":"Photos","kind":"social","password_group":"green","two_factor":"app","reset_via":"email"},
{"name":"Shopping","kind":"commerce","password_group":"blue","two_factor":"none","reset_via":"email"}]
def simulate(accounts):
    scenarios={}
    # leaked reused password
    from collections import Counter
    groups=Counter(a.get("password_group") for a in accounts if a.get("password_group"))
    reused=[g for g,c in groups.items() if c>1]
    scenarios["leaked_reused_password"]=[a["name"] for a in accounts if a.get("password_group") in reused and a.get("two_factor") in ("none","sms",None)]
    scenarios["inbox_takeover"]=[a["name"] for a in accounts if a.get("kind")=="email" or (a.get("reset_via")=="email" and a.get("two_factor") in ("none","sms",None))]
    scenarios["phone_number_takeover"]=[a["name"] for a in accounts if a.get("reset_via")=="phone" or a.get("two_factor")=="sms"]
    scenarios["phishing_page"]=[a["name"] for a in accounts if a.get("two_factor") in ("none","sms",None)]
    total=len(accounts) or 1
    worst=max(scenarios.values(),key=len) if scenarios else []
    score=max(0,round(100-(len(worst)/total)*70-(len(reused)*10)))
    fixes=[]
    if any(a.get("kind")=="email" and a.get("two_factor") in ("none","sms") for a in accounts): fixes.append("Put a passkey or authenticator app on the primary email account first; it resets almost everything else.")
    if reused: fixes.append("Give every account in a reused password group its own unique password from a password manager.")
    if any(a.get("two_factor")=="sms" for a in accounts): fixes.append("Move SMS codes to an authenticator app or passkey, starting with finance accounts.")
    if any(a.get("two_factor") in ("none",None) for a in accounts): fixes.append("Turn on two factor sign in for every account that still has none.")
    return {"accounts":len(accounts),"resilience_score":score,"scenarios":{k:sorted(set(v)) for k,v in scenarios.items()},"fix_first":fixes[:3],
    "findings":[finding("high" if len(worst)>=total/2 else "medium","One break can cascade",f"Worst case reaches {len(set(worst))} of {total} accounts.",fixes[0] if fixes else "Keep passkeys and unique passwords in place.")]}
if __name__=="__main__":
    ap=parser(); ap.add_argument("--accounts"); ap.add_argument("--example",action="store_true"); a=ap.parse_args()
    accounts=EXAMPLE if a.example or not a.accounts else json.load(open(a.accounts))
    save(a.dir,"cascade.json",simulate(accounts))
