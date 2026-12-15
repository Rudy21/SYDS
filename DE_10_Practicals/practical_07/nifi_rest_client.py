import os, requests, urllib3
from dotenv import load_dotenv
load_dotenv()
BASE=os.getenv("NIFI_URL","https://localhost:8443/nifi-api").rstrip("/")
USER=os.getenv("NIFI_USER","nifiadmin")
PASSWORD=os.getenv("NIFI_PASSWORD","nifiadmin123")
VERIFY=os.getenv("NIFI_VERIFY_TLS","false").lower()=="true"
if not VERIFY: urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class NiFiClient:
    def __init__(self):
        self.s=requests.Session(); self.s.verify=VERIFY
    def login(self):
        r=self.s.post(BASE+"/access/token",data={"username":USER,"password":PASSWORD},timeout=30)
        r.raise_for_status()
        self.s.headers["Authorization"]="Bearer "+r.text
    def root_id(self):
        r=self.s.get(BASE+"/flow/process-groups/root",timeout=30); r.raise_for_status()
        return r.json()["processGroupFlow"]["id"]
    def list_groups(self,parent):
        r=self.s.get(f"{BASE}/process-groups/{parent}/process-groups",timeout=30); r.raise_for_status()
        return r.json().get("processGroups",[])
    def create_group(self,parent,name):
        payload={"revision":{"version":0},"component":{"name":name,"position":{"x":400.0,"y":300.0}}}
        r=self.s.post(f"{BASE}/process-groups/{parent}/process-groups",json=payload,timeout=30)
        r.raise_for_status(); return r.json()

if __name__=="__main__":
    api=NiFiClient(); api.login(); root=api.root_id()
    print("Root:",root)
    print("Existing groups:",[g["component"]["name"] for g in api.list_groups(root)])
    created=api.create_group(root,"Python REST API Lab")
    print("Created:",created["component"]["name"],created["id"])
