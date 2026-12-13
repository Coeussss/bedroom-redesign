import json
import os
import urllib.request

req = urllib.request.Request(
    "http://" + os.environ["ANTIGRAVITY_LS_ADDRESS"] + "/product.v1.ConversationService/ListConversations",
    data=json.dumps({"pageSize": 50, "includeArchived": True}).encode("utf-8"),
    headers={
        "Content-Type": "application/json",
        "Connect-Protocol-Version": "1",
        "x-antigravity-csrf-token": os.environ["ANTIGRAVITY_CSRF_TOKEN"],
    },
)
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode("utf-8"))

for c in data.get("conversations", []):
    ann = c.get("annotations") or {}
    st = c.get("state") or {}
    title = ann.get("title") or st.get("summary") or "(untitled)"
    print(f"{c.get('id')} | {st.get('updateTime', '')} | {title}")
