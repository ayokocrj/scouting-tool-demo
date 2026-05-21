import json
import os

def fix_credentials():
    filepath = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\n8n_Pipeline_Chasr_V1.json"
    
    if not os.path.exists(filepath):
        print("❌ File not found")
        return
        
    with open(filepath, "r", encoding="utf-8") as f:
        workflow = json.load(f)
        
    for node in workflow.get("nodes", []):
        node_type = node.get("type", "")
        node_name = node.get("name", "")
        
        # Notion nodes
        if node_type in ["n8n-nodes-base.notion", "n8n-nodes-base.notionTrigger"]:
            node["credentials"] = {
                "notionApi": {
                    "id": "placeholder-notion-cred",
                    "name": "Notion Connection"
                }
            }
            print(f"Set Notion credential for: {node_name}")
            
        # Gemini nodes
        elif node_type == "@n8n/n8n-nodes-langchain.lmChatGoogleGemini":
            node["credentials"] = {
                "googleGeminiApi": {
                    "id": "placeholder-gemini-cred",
                    "name": "Google Gemini API Connection"
                }
            }
            print(f"Set Gemini credential for: {node_name}")
            
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(workflow, f, indent=2, ensure_ascii=False)
        
    print("✅ All credentials successfully fixed and mapped in the JSON file!")

if __name__ == "__main__":
    fix_credentials()
