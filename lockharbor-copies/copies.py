import argparse, json, os, sys
def parser():
    ap=argparse.ArgumentParser(); ap.add_argument("--dir",default="lockharbor-data"); ap.add_argument("--json",action="store_true"); return ap
def save(d,name,obj):
    os.makedirs(d,exist_ok=True); p=os.path.join(d,name)
    with open(p,"w") as f: json.dump(obj,f,indent=2)
    print(json.dumps(obj,indent=2)); return obj
def finding(sev,title,detail,fix): return {"severity":sev,"title":title,"detail":detail,"fix":fix}

# copies
import hashlib, json, os, time
def digest(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for chunk in iter(lambda:f.read(65536),b""): h.update(chunk)
    return h.hexdigest()
def check(folder,copies=1,offsite=False,offline=False):
    files=[]; newest=0
    for root,_,names in os.walk(folder):
        for name in names:
            p=os.path.join(root,name); newest=max(newest,os.path.getmtime(p))
            files.append({"path":os.path.relpath(p,folder),"bytes":os.path.getsize(p),"sha256":digest(p)})
    age_days=round((time.time()-newest)/86400,1) if newest else None
    findings=[]
    if not files: findings.append(finding("high","Backup folder is empty",folder,"Copy the files that matter and run this check again."))
    if age_days is not None and age_days>14: findings.append(finding("medium","Backup is stale",f"Newest file is {age_days} days old.","Refresh the backup and set a weekly reminder."))
    if copies<3: findings.append(finding("medium","Fewer than three copies",f"Declared copies: {copies}.","Aim for three copies, on two kinds of storage, with one offsite."))
    if not offsite: findings.append(finding("medium","No offsite copy declared","A fire, theft or ransomware event can take every local copy.","Add an encrypted cloud copy or a drive kept elsewhere."))
    if not offline: findings.append(finding("low","No offline copy declared","Ransomware can encrypt drives that stay plugged in.","Keep one copy disconnected between backups."))
    return {"folder":folder,"files":len(files),"total_bytes":sum(f["bytes"] for f in files),"newest_age_days":age_days,
    "three_two_one":{"copies":copies,"offsite":offsite,"offline":offline},"manifest":files,"findings":findings}
if __name__=="__main__":
    ap=parser(); ap.add_argument("folder"); ap.add_argument("--copies",type=int,default=1); ap.add_argument("--offsite",action="store_true"); ap.add_argument("--offline",action="store_true"); a=ap.parse_args()
    save(a.dir,"copies.json",check(a.folder,a.copies,a.offsite,a.offline))
