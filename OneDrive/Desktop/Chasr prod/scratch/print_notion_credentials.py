import json
import os
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

filepath = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\n8n_Pipeline_Chasr_V1.json"

if os.path.exists(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        workflow = json.load(f)
        
    for node in workflow.get("nodes", []):
        if "Validation" in node.get("name", "") or "Notion" in node.get("name", "") or "Log" in node.get("name", ""):
            print(f"Node: {node.get('name')}")
            print(f"Credentials: {node.get('credentials')}")
            print("-" * 30)
else:
    print("File not found")
