import os
import requests
import json

def load_env():
    env_vars = {}
    env_path = os.path.join(os.path.dirname(__file__), "..", "infrastructure", ".env")
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, val = line.split("=", 1)
                    env_vars[key.strip()] = val.strip().strip('"').strip("'")
    return env_vars

def test_notion():
    env_vars = load_env()
    token = env_vars.get("NOTION_API_KEY")
    if not token:
        print("❌ Error: NOTION_API_KEY not found in infrastructure/.env")
        return
    db_id = "5ae00ab0a9a34ca4884a810cbf4b58e9" # Trendtrack DB ID
    
    url = f"https://api.notion.com/v1/databases/{db_id}"
    headers = {
        "Authorization": f"Bearer {token}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            print("✅ Notion connection successful!")
            data = response.json()
            properties = data.get("properties", {})
            print(f"Database Name: {data.get('title', [{}])[0].get('plain_text', 'Unknown')}")
            print("\nProperties structure:")
            for prop_name, prop_val in properties.items():
                prop_type = prop_val.get("type")
                print(f"- {prop_name} ({prop_type})")
                if prop_type == "select":
                    options = [opt.get("name") for opt in prop_val.get("select", {}).get("options", [])]
                    print(f"  Options: {options}")
                elif prop_type == "multi_select":
                    options = [opt.get("name") for opt in prop_val.get("multi_select", {}).get("options", [])]
                    print(f"  Options: {options}")
        else:
            print(f"❌ Error {response.status_code}: {response.text}")
    except Exception as e:
        print(f"❌ Exception: {e}")

if __name__ == "__main__":
    test_notion()
