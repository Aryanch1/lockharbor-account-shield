import argparse, json, os, sys
def parser():
    ap=argparse.ArgumentParser(); ap.add_argument("--dir",default="lockharbor-data"); ap.add_argument("--json",action="store_true"); return ap
def save(d,name,obj):
    os.makedirs(d,exist_ok=True); p=os.path.join(d,name)
    with open(p,"w") as f: json.dump(obj,f,indent=2)
    print(json.dumps(obj,indent=2)); return obj
def finding(sev,title,detail,fix): return {"severity":sev,"title":title,"detail":detail,"fix":fix}

# briefing
import glob, json, os
PLAYBOOKS={"email_taken":["From a clean device, reset the email password and sign out all sessions.","Add a passkey, then check filters, forwarding and recovery addresses for changes you did not make.","Reset finance and shopping passwords that used that inbox."],
"money_moving":["Call the bank first and ask for a freeze and fraud case.","Change the bank password from a clean device and add a passkey or authenticator.","Save statements and messages for the dispute."],
"phone_number_taken":["Call the carrier and ask for a port freeze and SIM change lock.","Move codes from SMS to an authenticator app.","Reset email and finance passwords."]}
ORDER={"high":0,"medium":1,"low":2}
def brief(d):
    findings=[]
    for path in sorted(glob.glob(os.path.join(d,"*.json"))):
        try: data=json.load(open(path))
        except Exception: continue
        for item in data.get("findings",[]) if isinstance(data,dict) else []:
            item=dict(item); item["source"]=os.path.basename(path); findings.append(item)
    findings.sort(key=lambda x:ORDER.get(x.get("severity"),3))
    counts={k:sum(1 for f in findings if f.get("severity")==k) for k in ORDER}
    return {"counts":counts,"worst_first":findings,"first_hour_playbooks":PLAYBOOKS,
    "headline":f"{counts['high']} high, {counts['medium']} medium, {counts['low']} low findings across LockHarbor checks."}
if __name__=="__main__":
    ap=parser(); ap.add_argument("--playbook",choices=list(PLAYBOOKS)); a=ap.parse_args()
    out=brief(a.dir)
    if a.playbook: out={"playbook":a.playbook,"steps":PLAYBOOKS[a.playbook]}
    save(a.dir,"briefing.json",out)
