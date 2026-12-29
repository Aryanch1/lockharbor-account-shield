import argparse, json, os, sys
def parser():
    ap=argparse.ArgumentParser(); ap.add_argument("--dir",default="lockharbor-data"); ap.add_argument("--json",action="store_true"); return ap
def save(d,name,obj):
    os.makedirs(d,exist_ok=True); p=os.path.join(d,name)
    with open(p,"w") as f: json.dump(obj,f,indent=2)
    print(json.dumps(obj,indent=2)); return obj
def finding(sev,title,detail,fix): return {"severity":sev,"title":title,"detail":detail,"fix":fix}

# updates
import json, platform, sys
EXAMPLE=[{"name":"Web browser","current":"120","latest":"126","internet_facing":True,"known_exploited":True},
{"name":"Photo editor","current":"4.1","latest":"4.3","internet_facing":False,"known_exploited":False},
{"name":"Router firmware","current":"1.8","latest":"2.0","internet_facing":True,"known_exploited":False}]
def rank(items):
    def points(i): return (50 if i.get("known_exploited") else 0)+(25 if i.get("internet_facing") else 0)+(15 if i.get("severity")=="critical" else 8 if i.get("severity")=="high" else 0)
    ordered=sorted(items,key=points,reverse=True)
    for i in ordered: i["priority_score"]=points(i)
    findings=[finding("high" if i["priority_score"]>=50 else "medium",f"Update {i['name']}",f"{i.get('current','?')} to {i.get('latest','?')}"+(" and already exploited in the wild" if i.get("known_exploited") else ""),"Install the update, then restart the app or device if it asks.") for i in ordered]
    return {"python":sys.version.split()[0],"platform":platform.platform(),"updates_in_order":ordered,"findings":findings,"note":"Nothing is installed by this tool. It only puts the list in a safe order."}
if __name__=="__main__":
    ap=parser(); ap.add_argument("--inventory"); ap.add_argument("--example",action="store_true"); a=ap.parse_args()
    items=EXAMPLE if a.example or not a.inventory else json.load(open(a.inventory)); save(a.dir,"updates.json",rank(items))
