import argparse, json, os, sys
def parser():
    ap=argparse.ArgumentParser(); ap.add_argument("--dir",default="lockharbor-data"); ap.add_argument("--json",action="store_true"); return ap
def save(d,name,obj):
    os.makedirs(d,exist_ok=True); p=os.path.join(d,name)
    with open(p,"w") as f: json.dump(obj,f,indent=2)
    print(json.dumps(obj,indent=2)); return obj
def finding(sev,title,detail,fix): return {"severity":sev,"title":title,"detail":detail,"fix":fix}

# settings
import re
GUIDES={"instagram":["Private account if posts are personal","Hide activity status and story replies from strangers","Review tagged posts before they appear","Turn off precise location in posts and stories"],
"facebook":["Friends only for future posts","Limit who can look you up by email or phone","Review app and website logins","Turn off off platform activity sharing where offered"],
"google":["Pause location history if you do not use it","Review third party access and remove stale apps","Turn on passkeys and recovery options you control","Check ad personalization and data download settings"],
"iphone":["Precise location only for apps that need it","Tracking requests denied by default","Lock screen previews hidden","Automatic updates and stolen device protection on"],
"android":["Permission manager reviewed for location, mic and camera","Play Protect on","Lock screen notifications hidden","Automatic updates on"]}
PATTERNS={"email":r"[\w.+-]+@[\w-]+\.[\w.]+","phone":r"\b(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]\d{3}[-.\s]\d{4}\b",
"card_like":r"\b(?:\d[ -]?){13,19}\b","secret_key":r"\b(?:sk|api|key|token)[-_][A-Za-z0-9]{12,}\b","street_address":r"\b\d{1,6}\s+[A-Z][a-z]+(?:\s[A-Z][a-z]+)*\s(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Lane|Ln|Drive|Dr)\b"}
def scan_post(text):
    hits={name:re.findall(pattern,text) for name,pattern in PATTERNS.items()}
    hits={k:v for k,v in hits.items() if v}
    findings=[finding("high",f"Draft contains a possible {name}","Matched text is hidden in this report.","Remove it before posting, or share it only in a private channel.") for name in hits]
    return {"safe_to_post":not hits,"hit_types":sorted(hits),"findings":findings}
if __name__=="__main__":
    ap=parser(); ap.add_argument("app",nargs="?"); ap.add_argument("--post"); a=ap.parse_args()
    if a.post: save(a.dir,"settings.json",scan_post(a.post))
    else:
        key=(a.app or "").lower(); guide=GUIDES.get(key)
        save(a.dir,"settings.json",{"app":key or "general","settings":guide or ["Review who can see posts","Review location sharing","Remove stale third party access","Turn on passkeys"],"known_apps":sorted(GUIDES),"findings":[]})
