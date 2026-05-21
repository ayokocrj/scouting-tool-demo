import json
import os

filepath = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\n8n_Pipeline_Chasr_V1.json"

if os.path.exists(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        workflow = json.load(f)
    print(f"Number of nodes: {len(workflow.get('nodes', []))}")
    print("Nodes names:")
    for n in workflow.get("nodes", []):
        print(f"- {n.get('name')}")
else:
    print("File not found")
