import os
import sys
import requests
import json
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def inspect_payload():
    # Load from .env
    api_key = None
    env_path = os.path.join(os.path.dirname(__file__), "..", "infrastructure", ".env")
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip().startswith("TRENDTRACK_API_KEY="):
                    api_key = line.split("=", 1)[1].strip().strip('"').strip("'")
                    break
                    
    if not api_key:
        print("❌ Erreur : TRENDTRACK_API_KEY non trouvée dans .env.")
        sys.exit(1)

    url = "https://api.trendtrack.io/v1/workspace/top-ads?sortBy=rankDelta7d&limit=1"
    headers = {
        "Authorization": f"Bearer {api_key}"
    }
    
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            print("=== RAW PAYLOAD FROM TRENDTRACK ===")
            print(json.dumps(data, indent=2, ensure_ascii=False))
        else:
            print(f"❌ Error {response.status_code}: {response.text}")
    except Exception as e:
        print(f"❌ Exception: {e}")

if __name__ == "__main__":
    inspect_payload()
