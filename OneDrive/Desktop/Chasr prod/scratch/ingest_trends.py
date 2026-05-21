import os
import sys
import json
import requests
import io
from google import genai
from google.genai import types

# Configurer la console pour supporter l'encodage UTF-8 (notamment pour Windows et les emojis)
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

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

def query_notion_exists(ad_id, token, database_id):
    url = f"https://api.notion.com/v1/databases/{database_id}/query"
    headers = {
        "Authorization": f"Bearer {token}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
    # We query the database to find if any page title (Nom de la Trend) contains the ad_id
    payload = {
        "filter": {
            "property": "Nom de la Trend",
            "title": {
                "contains": ad_id
            }
        }
    }
    
    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 200:
        results = response.json().get("results", [])
        return len(results) > 0
    else:
        print(f"⚠️ Erreur lors de la vérification Notion ({response.status_code}): {response.text}")
        return False

def push_trend_to_notion(trend_data, token, database_id):
    url = "https://api.notion.com/v1/pages"
    headers = {
        "Authorization": f"Bearer {token}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
    payload = {
        "parent": {
            "database_id": database_id
        },
        "properties": {
            "Nom de la Trend": {
                "title": [
                    {
                        "text": {
                            "content": trend_data["trend_name"]
                        }
                    }
                ]
            },
            "Biais Cognitif": {
                "select": {
                    "name": trend_data["biais_cognitif"]
                }
            },
            "Audio Link": {
                "url": trend_data["audio_link"] or "https://api.trendtrack.io"
            },
            "Hook Structure": {
                "rich_text": [
                    {
                        "text": {
                            "content": trend_data["hook_structure"]
                        }
                    }
                ]
            }
        }
    }
    
    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 200:
        print(f"✅ Tendance ajoutée avec succès dans Notion : {trend_data['trend_name']}")
        return True
    else:
        print(f"❌ Erreur lors de l'insertion Notion ({response.status_code}) : {response.text}")
        return False

def main():
    print("========== 🚀 DÉBUT DE L'INGESTION DES TENDANCES TRENDTRACK ==========\n")
    
    # 1. Chargement des clés
    env_vars = load_env()
    trendtrack_key = env_vars.get("TRENDTRACK_API_KEY")
    notion_token = env_vars.get("NOTION_API_KEY")
    gemini_key = env_vars.get("GEMINI_API_KEY")
    
    if not trendtrack_key or not notion_token or not gemini_key:
        print("❌ Erreur : Clés API manquantes dans infrastructure/.env.")
        print(f"Trendtrack Key: {'Trouvée' if trendtrack_key else 'Manquante'}")
        print(f"Notion Token: {'Trouvé' if notion_token else 'Manquant'}")
        print(f"Gemini Key: {'Trouvée' if gemini_key else 'Manquante'}")
        sys.exit(1)
        
    # Exposer la clé Gemini dans l'environnement pour le SDK google-genai
    os.environ["GEMINI_API_KEY"] = gemini_key
    client = genai.Client()
    
    notion_db_id = "5ae00ab0a9a34ca4884a810cbf4b58e9"
    
    # 2. Récupération des top-ads depuis Trendtrack
    print("🔄 Récupération des 5 top ads les plus performantes (sortBy=rankDelta7d)...")
    url = "https://api.trendtrack.io/v1/workspace/top-ads?sortBy=rankDelta7d&limit=5"
    headers = {
        "Authorization": f"Bearer {trendtrack_key}"
    }
    
    try:
        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            print(f"❌ Erreur lors de l'appel Trendtrack ({response.status_code}) : {response.text}")
            sys.exit(1)
            
        payload = response.json()
        ads_data = payload.get("data", [])
        print(f"✅ {len(ads_data)} publicités récupérées.")
        print(f"Crédits restants (X-Credits-Remaining) : {response.headers.get('X-Credits-Remaining', 'N/A')}")
        
    except Exception as e:
        print(f"❌ Exception lors de l'appel Trendtrack : {e}")
        sys.exit(1)
        
    # 3. Traitement de chaque ad
    for idx, item in enumerate(ads_data):
        brand_name = item.get("brandtracker", {}).get("name", "Unknown Brand")
        ad = item.get("ad", {})
        ad_id = ad.get("id")
        
        if not ad_id:
            continue
            
        print(f"\n--- Publicité #{idx+1} ({brand_name} - {ad_id}) ---")
        
        # A. Vérifier si elle existe déjà dans Notion
        if query_notion_exists(ad_id, notion_token, notion_db_id):
            print(f"ℹ️ La publicité {ad_id} a déjà été importée. Passage au suivant.")
            continue
            
        print(f"🆕 Nouvelle publicité détectée ! Lancement de l'analyse IA...")
        
        # B. Préparation du prompt pour Gemini
        body_text = ad.get("content", {}).get("body", "")
        transcript_text = ad.get("content", {}).get("transcript", "")
        
        gemini_system_prompt = """Tu es un expert en marketing digital et en création de contenu UGC chez Chasr.
Analyse les détails d'une publicité (transcription vidéo et texte d'accroche) et extrais les informations nécessaires au format JSON.

IMPORTANT : Pour le biais cognitif, tu DOIS choisir STRICTEMENT une seule valeur parmi la liste suivante :
- Biais de confirmation
- Réciprocité
- Biais de négativité
- Preuve sociale (Social Proof)
- Biais de récence
- FOMO / Rareté
- Biais de simplicité
- Biais de curiosité
- Relatability
- Aucun / Autre

Format de sortie JSON obligatoire :
{
  "trend_name": "Titre accrocheur format: '[Nom de la Marque] - [Courte description du format ou du hook]'",
  "biais_cognitif": "Une des valeurs de la liste ci-dessus",
  "hook_structure": "La structure exacte du Hook identifié (ex: 'Ne faites jamais cette erreur avec...')"
}
"""
        prompt = f"""Données de la publicité :
- Marque : {brand_name}
- Texte d'accroche (Body) : {body_text}
- Transcription vidéo (Transcript) : {transcript_text}

Analyse ces données et renvoie le JSON structuré."""
        
        try:
            gemini_response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=gemini_system_prompt,
                    response_mime_type="application/json"
                )
            )
            analysis = json.loads(gemini_response.text)
            
            # C. Nettoyer et formater
            trend_name = analysis.get("trend_name", f"{brand_name} - Trend")
            # S'assurer que le ad_id est présent dans le titre pour le filtre anti-doublon
            if ad_id not in trend_name:
                trend_name = f"{trend_name} ({ad_id})"
                
            biais = analysis.get("biais_cognitif", "Aucun / Autre")
            hook_str = analysis.get("hook_structure", "")
            
            media_url = ad.get("media", {}).get("mediaUrl") or ad.get("media", {}).get("thumbnailUrl") or ""
            
            trend_to_insert = {
                "trend_name": trend_name,
                "biais_cognitif": biais,
                "audio_link": media_url,
                "hook_structure": hook_str
            }
            
            print(f"📊 Analyse IA :")
            print(f"  - Titre formaté : {trend_name}")
            print(f"  - Biais cognitif : {biais}")
            print(f"  - Hook structure : {hook_str}")
            
            # D. Insérer dans Notion
            push_trend_to_notion(trend_to_insert, notion_token, notion_db_id)
            
        except Exception as e:
            print(f"❌ Échec de l'analyse Gemini ou de l'écriture Notion : {e}")
            
    print("\n========== 🎉 INGESTION DES TENDANCES TERMINÉE ==========")

if __name__ == "__main__":
    main()
