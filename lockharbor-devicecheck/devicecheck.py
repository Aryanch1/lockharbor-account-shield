import argparse, json, os, sys
def parser():
    ap=argparse.ArgumentParser(); ap.add_argument("--dir",default="lockharbor-data"); ap.add_argument("--json",action="store_true"); return ap
def save(d,name,obj):
    os.makedirs(d,exist_ok=True); p=os.path.join(d,name)
    with open(p,"w") as f: json.dump(obj,f,indent=2)
    print(json.dumps(obj,indent=2)); return obj
def finding(sev,title,detail,fix): return {"severity":sev,"title":title,"detail":detail,"fix":fix}

# devicecheck
import platform, shutil, subprocess
def run(cmd):
    try:
        r=subprocess.run(cmd,capture_output=True,text=True,timeout=10); return (r.stdout+r.stderr).strip()[:500]
    except Exception as exc: return f"NOT CHECKED: {exc}"
def scan():
    system=platform.system(); checks={}
    checks["system"]=platform.platform()
    if system=="Darwin":
        checks["disk_encryption"]=run(["fdesetup","status"]); checks["firewall"]=run(["/usr/libexec/ApplicationFirewall/socketfilterfw","--getglobalstate"])
    elif system=="Linux":
        checks["disk_encryption"]=run(["lsblk","-o","NAME,TYPE,FSTYPE"]) if shutil.which("lsblk") else "NOT CHECKED: lsblk missing"
        checks["firewall"]=run(["ufw","status"]) if shutil.which("ufw") else "NOT CHECKED: ufw missing"
    elif system=="Windows":
        checks["disk_encryption"]=run(["manage-bde","-status"]); checks["firewall"]=run(["netsh","advfirewall","show","allprofiles","state"])
    else: checks["disk_encryption"]="NOT CHECKED"; checks["firewall"]="NOT CHECKED"
    findings=[]
    joined=" ".join(str(v).lower() for v in checks.values())
    if "off" in joined or "disabled" in joined: findings.append(finding("high","A device protection looks off",str(checks),"Turn on disk encryption and the firewall, then scan again."))
    if "not checked" in joined: findings.append(finding("low","Some device checks could not run",str(checks),"Check those settings by hand. NOT CHECKED never means safe."))
    return {"checks":checks,"phone_checklist":["Automatic updates on","Strong passcode and biometric unlock","Find my device on","App permissions reviewed for location, mic and photos"],
    "router_checklist":["Admin password changed from the default","Firmware automatic updates on","WPA2 or WPA3 with a long Wi-Fi password","Remote administration off"],"findings":findings}
if __name__=="__main__":
    a=parser().parse_args(); save(a.dir,"devicecheck.json",scan())
