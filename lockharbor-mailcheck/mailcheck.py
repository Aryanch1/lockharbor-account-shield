import argparse, json, os, sys
def parser():
    ap=argparse.ArgumentParser(); ap.add_argument("--dir",default="lockharbor-data"); ap.add_argument("--json",action="store_true"); return ap
def save(d,name,obj):
    os.makedirs(d,exist_ok=True); p=os.path.join(d,name)
    with open(p,"w") as f: json.dump(obj,f,indent=2)
    print(json.dumps(obj,indent=2)); return obj
def finding(sev,title,detail,fix): return {"severity":sev,"title":title,"detail":detail,"fix":fix}

# mailcheck
import mailbox, re
from email import policy
from email.parser import BytesParser
URGENCY=["urgent","immediately","verify now","account suspended","act now","within 24 hours","final notice"]
BRANDS={"paypal":"paypal.com","apple":"apple.com","microsoft":"microsoft.com","amazon":"amazon.com","google":"google.com","netflix":"netflix.com"}
def score_text(text,headers=None):
    headers=headers or {}; low=text.lower(); score=0; reasons=[]
    for phrase in URGENCY:
        if phrase in low: score+=15; reasons.append(f"Pressure language: '{phrase}'")
    urls=re.findall(r"https?://([^/\s\"'<>]+)",low)
    for host in urls:
        if re.fullmatch(r"\d+\.\d+\.\d+\.\d+",host): score+=30; reasons.append(f"Link goes to a raw IP address: {host}")
        if host.count("-")>=3: score+=10; reasons.append(f"Link host looks padded with hyphens: {host}")
        for brand,domain in BRANDS.items():
            if brand in host and not host.endswith(domain): score+=35; reasons.append(f"Link mentions {brand} but is not {domain}: {host}")
    sender=(headers.get("From") or "").lower()
    for brand,domain in BRANDS.items():
        if brand in sender and domain not in sender: score+=35; reasons.append(f"Sender claims {brand} but address is not on {domain}")
    auth=(headers.get("Authentication-Results") or "").lower()
    if "spf=fail" in auth or "dkim=fail" in auth or "dmarc=fail" in auth: score+=30; reasons.append("Sender authentication failed (SPF, DKIM or DMARC)")
    if re.search(r"\b(password|one.time code|gift card|wire transfer)\b",low): score+=15; reasons.append("Asks for a password, code, gift card or wire transfer")
    score=min(score,100)
    verdict="likely phishing" if score>=50 else "suspicious, verify another way" if score>=25 else "no strong phishing signals found"
    return {"score":score,"verdict":verdict,"reasons":reasons,"links":sorted(set(urls))}
def scan(path):
    results=[]
    if path.endswith(".mbox"):
        for msg in mailbox.mbox(path):
            body=""
            if msg.is_multipart():
                for part in msg.walk():
                    if part.get_content_type()=="text/plain":
                        try: body+=part.get_payload(decode=True).decode(errors="ignore")
                        except Exception: pass
            else:
                try: body=msg.get_payload(decode=True).decode(errors="ignore")
                except Exception: body=str(msg.get_payload())
            r=score_text(body+" "+str(msg.get("Subject","")),dict(msg)); r["subject"]=msg.get("Subject"); results.append(r)
    else:
        raw=open(path,"rb").read()
        if path.endswith(".eml"):
            msg=BytesParser(policy=policy.default).parsebytes(raw); r=score_text(str(msg),dict(msg)); r["subject"]=msg.get("Subject"); results.append(r)
        else: results.append(score_text(raw.decode(errors="ignore")))
    findings=[finding("high" if r["score"]>=50 else "medium",f"Message scored {r['score']}/100: {r.get('subject') or 'pasted message'}","; ".join(r["reasons"]) or r["verdict"],"Do not click links in it. Open the service directly in its app or by typing its address.") for r in results if r["score"]>=25]
    return {"messages":results,"findings":findings}
if __name__=="__main__":
    ap=parser(); ap.add_argument("path"); a=ap.parse_args(); save(a.dir,"mailcheck.json",scan(a.path))
