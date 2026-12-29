import argparse, json, os, sys
def parser():
    ap=argparse.ArgumentParser(); ap.add_argument("--dir",default="lockharbor-data"); ap.add_argument("--json",action="store_true"); return ap
def save(d,name,obj):
    os.makedirs(d,exist_ok=True); p=os.path.join(d,name)
    with open(p,"w") as f: json.dump(obj,f,indent=2)
    print(json.dumps(obj,indent=2)); return obj
def finding(sev,title,detail,fix): return {"severity":sev,"title":title,"detail":detail,"fix":fix}

# watchlist
import hashlib, json, os
def fingerprint(item): return hashlib.sha256(json.dumps(item,sort_keys=True).encode()).hexdigest()[:16]
def load(path,default):
    return json.load(open(path)) if os.path.exists(path) else default
def main():
    ap=parser(); sub=ap.add_subparsers(dest="cmd",required=True)
    w=sub.add_parser("watch"); w.add_argument("--name"); w.add_argument("--email",action="append",default=[]); w.add_argument("--allow-email-lookup",choices=["yes","no"],default="no")
    s=sub.add_parser("scan"); s.add_argument("--findings",help="JSON list of findings from a lookup the user approved")
    sc=sub.add_parser("schedule"); sc.add_argument("--day",default="sun"); sc.add_argument("--time",default="10:00")
    r=sub.add_parser("report"); a=ap.parse_args(); os.makedirs(a.dir,exist_ok=True)
    cfg_path=os.path.join(a.dir,"watchlist.json"); seen_path=os.path.join(a.dir,"watchlist-seen.json")
    if a.cmd=="watch":
        cfg={"name":a.name,"emails":a.email,"allow_email_lookup":a.allow_email_lookup=="yes"}; save(a.dir,"watchlist.json",cfg); return
    if a.cmd=="schedule":
        out={"day":a.day,"time":a.time,"options":[f"Ask your assistant app for a weekly task every {a.day} at {a.time} that runs the watchlist scan and reports only new items.",
        f"Cron example: minute hour * * {a.day} python3 lockharbor-watchlist/watchlist.py scan --findings findings.json"],
        "note":"This prints a schedule. It does not install one. The computer must be awake at that time."}; save(a.dir,"watchlist-schedule.json",out); return
    if a.cmd=="scan":
        cfg=load(cfg_path,{})
        if not cfg.get("allow_email_lookup") and not a.findings:
            save(a.dir,"watchlist-report.json",{"status":"NOT CHECKED","reason":"Email lookup is not allowed yet, and no findings file was given.","findings":[]}); return
        items=json.load(open(a.findings)) if a.findings else []
        seen=set(load(seen_path,[])); new=[i for i in items if fingerprint(i) not in seen]
        seen.update(fingerprint(i) for i in items); json.dump(sorted(seen),open(seen_path,"w"),indent=2)
        findings=[finding("high","New exposure found",str(i),"Change the affected password, turn on a passkey, and start a removal request.") for i in new]
        save(a.dir,"watchlist-report.json",{"new_count":len(new),"new":new,"findings":findings}); return
    if a.cmd=="report":
        print(json.dumps(load(os.path.join(a.dir,"watchlist-report.json"),{"status":"no scan yet"}),indent=2))
if __name__=="__main__": main()
