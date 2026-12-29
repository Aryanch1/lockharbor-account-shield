import argparse, json, os, sys
def parser():
    ap=argparse.ArgumentParser(); ap.add_argument("--dir",default="lockharbor-data"); ap.add_argument("--json",action="store_true"); return ap
def save(d,name,obj):
    os.makedirs(d,exist_ok=True); p=os.path.join(d,name)
    with open(p,"w") as f: json.dump(obj,f,indent=2)
    print(json.dumps(obj,indent=2)); return obj
def finding(sev,title,detail,fix): return {"severity":sev,"title":title,"detail":detail,"fix":fix}

# passwords
import csv, hashlib, math, urllib.request
from collections import defaultdict
def strength(pw):
    pool=(26 if any(c.islower() for c in pw) else 0)+(26 if any(c.isupper() for c in pw) else 0)+(10 if any(c.isdigit() for c in pw) else 0)+(32 if any(not c.isalnum() for c in pw) else 0)
    bits=round(len(pw)*math.log2(pool)) if pool else 0
    return bits
def breach_count(pw):
    digest=hashlib.sha1(pw.encode()).hexdigest().upper(); prefix,suffix=digest[:5],digest[5:]
    req=urllib.request.Request(f"https://api.pwnedpasswords.com/range/{prefix}",headers={"User-Agent":"LockHarbor"})
    with urllib.request.urlopen(req,timeout=15) as resp: text=resp.read().decode()
    for line in text.splitlines():
        h,count=line.split(":")
        if h==suffix: return int(count)
    return 0
def audit(path,online=False):
    rows=list(csv.DictReader(open(path,newline="",encoding="utf-8-sig")))
    def pick(row,*names):
        for n in names:
            for k,v in row.items():
                if k and k.strip().lower()==n and v: return v.strip()
        return ""
    entries=[]
    for row in rows:
        pw=pick(row,"password","pass","login_password")
        if not pw: continue
        entries.append({"site":pick(row,"url","website","site","name","title") or "unknown","username":pick(row,"username","user","login_username","email"),"password":pw})
    groups=defaultdict(list)
    for e in entries: groups[hashlib.sha256(e["password"].encode()).hexdigest()].append(e["site"])
    reused=[sites for sites in groups.values() if len(sites)>1]
    weak=[{"site":e["site"],"bits":strength(e["password"])} for e in entries if strength(e["password"])<50 or len(e["password"])<12]
    breached=[]
    if online:
        for e in entries:
            c=breach_count(e["password"])
            if c: breached.append({"site":e["site"],"seen_in_breaches":c})
    findings=[]
    for sites in reused: findings.append(finding("high","One password opens several accounts",", ".join(sorted(sites)),"Change each site to its own long password from a password manager."))
    for item in weak: findings.append(finding("medium",f"Weak password at {item['site']}",f"About {item['bits']} bits of guessing strength.","Replace it with a generated password of at least 16 characters."))
    for item in breached: findings.append(finding("high",f"Breached password at {item['site']}",f"Seen {item['seen_in_breaches']} times in known breach data.","Change it now and turn on two factor sign in."))
    return {"entries_checked":len(entries),"reused_groups":[sorted(s) for s in reused],"weak":weak,"breached":breached,"online_check":online,"findings":findings,
    "privacy":"Passwords are never printed. The optional online check sends only the first five characters of a SHA-1 hash."}
if __name__=="__main__":
    ap=parser(); ap.add_argument("path"); ap.add_argument("--online",action="store_true",help="check hash prefixes against Have I Been Pwned"); a=ap.parse_args()
    save(a.dir,"passwords.json",audit(a.path,a.online))
