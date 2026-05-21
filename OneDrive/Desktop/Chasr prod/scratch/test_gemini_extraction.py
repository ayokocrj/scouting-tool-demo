import os
import json
import sys
import io
from google import genai
from google.genai import types

# Configurer la console pour supporter l'encodage UTF-8 (notamment pour Windows et les emojis)
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Assurez-vous d'avoir défini la variable d'environnement GEMINI_API_KEY
# Ex: $env:GEMINI_API_KEY="votre_cle_api" en PowerShell avant de lancer.
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    print("❌ Erreur: La variable d'environnement GEMINI_API_KEY n'est pas définie.")
    print("Veuillez la définir avant d'exécuter le script :")
    print('En PowerShell : $env:GEMINI_API_KEY="votre_cle"')
    print('En Bash : export GEMINI_API_KEY="votre_cle"')
    sys.exit(1)

# Le client s'initialise automatiquement avec la variable GEMINI_API_KEY
client = genai.Client()

# 1. Mock des données d'entrée (Trendtrack & Brief Client)
mock_trend = {
    "trend_name": "POV: Quand tu découvres le secret de ton amie",
    "format_description": "Vidéo face caméra style confidence chuchotée. L'acteur commence par 'Ne le dis à personne mais...' puis montre le produit discret avant de filmer sa peau ultra lumineuse."
}

mock_brief = {
    "product_name": "Glow Oil Sérum - Chasr Skin",
    "icp_description": "Jeunes actives de 25-35 ans, urbaines, fatiguées du teint terne lié à la pollution et recherchant un éclat sain instantané sans effet collant.",
    "main_benefit": "Éclat 'dewy' immédiat, hydratation 24h, formule 100% naturelle, absorption en 10 secondes."
}

print("========== 🚀 DÉBUT DU TEST DE STRUCTURATION IA ==========\n")

# --- ÉTAPE 1 : AGENT ANALYSTE ---
print("--- 🧠 Étape 1 : Agent Analyste (Extraction de la Trend) ---")
analyst_system_prompt = """Tu es un stratège créatif expert en UGC et en algorithmes TikTok/Reels.
Ton rôle est d'analyser un "Trend Item" brut et d'en extraire la mécanique psychologique profonde pour qu'elle puisse être reproduite pour n'importe quel produit.

Format de Sortie STRICTEMENT en JSON :
{
  "biais_cognitif": "Nom du biais cognitif identifié (ex: Negativity bias, FOMO, Curiosity Gap, Relatability)",
  "hook_structure": "La structure exacte du hook (les 3 premières secondes)",
  "ton": "Ton de la vidéo (ex: Énergique, Confessionnel, Éducatif)",
  "instructions_camera": "Description des angles et actions caméra de départ"
}"""

analyst_prompt = f"""Données d'entrée :
- Nom de la trend : {mock_trend['trend_name']}
- Format : {mock_trend['format_description']}

Analyse cette trend et renvoie le JSON structuré."""

try:
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=analyst_prompt,
        config=types.GenerateContentConfig(
            system_instruction=analyst_system_prompt,
            response_mime_type="application/json"
        )
    )
    analyst_result = json.loads(response.text)
    print("✅ Extraction de la Trend réussie ! JSON généré :")
    print(json.dumps(analyst_result, indent=2, ensure_ascii=False))
except Exception as e:
    print(f"❌ Échec de l'Agent Analyste : {e}")
    sys.exit(1)

print("\n--------------------------------------------------\n")

# --- ÉTAPE 2 : AGENT RÉDACTEUR ---
print("--- ✍️ Étape 2 : Agent Rédacteur (Génération du Script V1) ---")
writer_system_prompt = """Tu es un Copywriter UGC d'élite travaillant pour l'agence Chasr.
Ta mission est d'écrire un script vidéo percutant (15-30 secondes) en fusionnant un Brief Produit et une Stratégie de Trend.

Directives de marque (Chasr) :
- Le ton doit être 100% organique et natif. Cela ne doit jamais ressembler à une publicité scriptée.
- Pas de mots marketing bateau ("Révolutionnaire", "Incroyable", "Achetez maintenant").
- Pense visuel : le script doit décrire ce que fait l'acteur autant que ce qu'il dit.
- Parle comme un Gen Z / Millennial naturel, utilise des mots de liaison conversationnels ("Bref", "Honnêtement", "Écoutez").

Format de Sortie en JSON :
{
  "hook": "Le script audio des 3 premières secondes",
  "body": "Le développement du problème et de la solution",
  "cta": "L'appel à l'action final",
  "scenes": [
    {
      "scene_number": 1,
      "visual_instructions": "Ce que fait l'acteur, angles de caméra, gestes",
      "audio_script": "Ce que dit l'acteur"
    }
  ]
}"""

writer_prompt = f"""Contexte fourni :
[BRIEF CLIENT]
- Produit : {mock_brief['product_name']}
- ICP : {mock_brief['icp_description']}
- Bénéfice principal : {mock_brief['main_benefit']}

[STRATÉGIE TREND]
- Biais cognitif : {analyst_result.get('biais_cognitif')}
- Structure du Hook : {analyst_result.get('hook_structure')}
- Ton requis : {analyst_result.get('ton')}

Rédige le script UGC final en respectant le format JSON ci-dessus."""

try:
    response_writer = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=writer_prompt,
        config=types.GenerateContentConfig(
            system_instruction=writer_system_prompt,
            response_mime_type="application/json"
        )
    )
    writer_result = json.loads(response_writer.text)
    print("✅ Génération du Script V1 réussie ! JSON généré :")
    print(json.dumps(writer_result, indent=2, ensure_ascii=False))
except Exception as e:
    print(f"❌ Échec de l'Agent Rédacteur : {e}")
    sys.exit(1)

print("\n--------------------------------------------------\n")

# --- ÉTAPE 3 : AGENT CRITIQUE ---
print("--- 🛡️ Étape 3 : Agent Critique (Validation & Score) ---")
critic_system_prompt = """Tu es le Directeur de Création de Chasr. Tu as l'œil le plus affûté de l'industrie pour détecter ce qui retient l'attention sur les réseaux sociaux.
Ta mission est d'évaluer un script UGC généré par ton équipe et de vérifier s'il est prêt pour la production.

Critères d'évaluation (Score sur 100) :
1. Puissance du Hook (0-30 pts) : Les 3 premières secondes créent-elles un "scroll-stop" immédiat ?
2. Adéquation ICP (0-30 pts) : Le langage et le problème évoqué parlent-ils viscéralement au client cible ?
3. Naturel/Organique (0-20 pts) : Y a-t-il des mots de vendeurs ? Est-ce que ça sonne faux ?
4. Faisabilité visuelle (0-20 pts) : Les actions demandées à l'acteur sont-elles réalistes à tourner chez soi ?

Format de Sortie en JSON obligatoire :
{
  "score": 85,  # Remplacer par la note finale calculée sur 100
  "approved": true,  # true si le score est >= 85, sinon false
  "feedback": "Commentaires détaillés point par point sur la puissance du hook, l'ICP, le ton et le visuel."
}"""

critic_prompt = f"""Évalue le script suivant produit par le rédacteur :
{json.dumps(writer_result, ensure_ascii=False)}

Renvoie ton verdict au format JSON."""

try:
    response_critic = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=critic_prompt,
        config=types.GenerateContentConfig(
            system_instruction=critic_system_prompt,
            response_mime_type="application/json"
        )
    )
    critic_result = json.loads(response_critic.text)
    print("✅ Évaluation du Critique réussie ! JSON généré :")
    print(json.dumps(critic_result, indent=2, ensure_ascii=False))
except Exception as e:
    print(f"❌ Échec de l'Agent Critique : {e}")
    sys.exit(1)

print("\n========== 🎉 FIN DU TEST DE STRUCTURATION AVEC SUCCÈS ==========")
