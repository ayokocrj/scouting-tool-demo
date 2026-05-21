import json
import os

filepath = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\n8n_Pipeline_Chasr_V1.json"

if os.path.exists(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        workflow = json.load(f)
    print("SUCCESS: Read workflow.")
    for node in workflow.get("nodes", []):
        node_type = node.get("type", "")
        if "notion" in node_type or "gemini" in node_type or "lmChatGoogleGemini" in node_type:
            print(f"- Node: {node.get('name')} | Credentials: {node.get('credentials')}")
else:
    print("ERROR: File not found")
