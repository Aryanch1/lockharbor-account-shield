import argparse, json, os, sys
def parser():
    ap=argparse.ArgumentParser(); ap.add_argument("--dir",default="lockharbor-data"); ap.add_argument("--json",action="store_true"); return ap
def save(d,name,obj):
    os.makedirs(d,exist_ok=True); p=os.path.join(d,name)
    with open(p,"w") as f: json.dump(obj,f,indent=2)
    print(json.dumps(obj,indent=2)); return obj
def finding(sev,title,detail,fix): return {"severity":sev,"title":title,"detail":detail,"fix":fix}

# removal
import json, os
from datetime import date, timedelta
BROKERS=[{"name":"People Search Site","opt_out":"Use the site privacy or opt out page, then confirm by email."},
{"name":"Data Broker","opt_out":"Use the broker consumer rights or do not sell page."},
{"name":"Address Listing Site","opt_out":"Claim the listing, request removal, and keep the confirmation number."}]
def letter(name,detail,broker):
    return (f"Subject: Removal request for my personal information\n\nHello {broker} team,\n\n"
    f"I am {name}. Please remove my personal information from your service and stop selling or sharing it. "
    f"The listing shows: {detail}.\n\nPlease confirm in writing when removal is complete, and tell me how long suppression lasts. "
    "This is a template request, not legal advice.\n")
def main():
    ap=parser(); sub=ap.add_subparsers(dest="cmd",required=True); sub.add_parser("list")
    g=sub.add_parser("letter"); g.add_argument("--name",required=True); g.add_argument("--detail",required=True); g.add_argument("--broker",required=True)
    t=sub.add_parser("track"); t.add_argument("--broker",required=True); t.add_argument("--status",default="requested")
    a=ap.parse_args()
    if a.cmd=="list": save(a.dir,"removal.json",{"brokers":BROKERS,"recheck_in_days":45,"findings":[]}); return
    if a.cmd=="letter":
        text=letter(a.name,a.detail,a.broker); os.makedirs(a.dir,exist_ok=True)
        path=os.path.join(a.dir,"removal-letter.txt"); open(path,"w").write(text); print(text); print(path); return
    path=os.path.join(a.dir,"removal-tracker.json"); rows=json.load(open(path)) if os.path.exists(path) else []
    rows.append({"broker":a.broker,"status":a.status,"date":date.today().isoformat(),"recheck":(date.today()+timedelta(days=45)).isoformat()})
    save(a.dir,"removal-tracker.json",{"requests":rows,"findings":[]})
if __name__=="__main__": main()
