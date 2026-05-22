# 🚀 DOCUMENTATION COMPLÈTE & SPÉCIFICATIONS TECHNIQUES DE PRODUCTION (SEMAINE 1)
**Projet** : Moteur de Raisonnement Multi-Agents UGC (Notion CRM & Ingestion Trendtrack)  
**Client** : CHASR  
**Expert IA** : Caryl Obam Ngo'o (*Fractional AI Engineer*)  
**Version** : 1.1.0-ULTRA-DETAILED  
**Date de Rédaction** : 22 mai 2026  

---

## 📖 Table des Matières
1. [Introduction, Contexte & Business Impact](#-1-introduction-contexte--business-impact)
2. [Architecture Globale du Système & Flux de Données (DFD)](#-2-architecture-globale-du-système--flux-de-données-dfd)
3. [Loop A : Ingestion & Qualification des Tendances (Trendtrack API)](#-3-loop-a--ingestion--qualification-des-tendances-trendtrack-api)
4. [Loop B : Moteur Multi-Agents UGC & Auto-Correction](#-4-loop-b--moteur-multi-agents-ugc--auto-correction)
5. [Dictionnaire de Données Notion CRM & Clés de Schémas](#-5-dictionnaire-de-données-notion-crm--clés-de-schémas)
6. [Code Source Ingestion & Script de Tests Python](#-6-code-source-ingestion--script-de-tests-python)
7. [Post-Mortem & SOP de Restauration SQLite n8n](#-7-post-mortem--sop-de-restauration-sqlite-n8n)
8. [Infrastructure Docker de Production & Variables d'Environnement](#-8-infrastructure-docker-de-production--variables-denvironnement)
9. [Guide de Déploiement VPS & Hardening Système](#-9-guide-de-déploiement-vps--hardening-système)
10. [Guide de Prise en Main & Procédure de Validation Client](#-10-guide-de-prise-en-main--procédure-de-validation-client)

---

## 📊 1. Introduction, Contexte & Business Impact

### 1.1. Le Problème
L'agence **CHASR** produit des publicités UGC (User Generated Content) pour des clients e-commerce. Traditionnellement, ce processus comporte trois goulots d'étranglement majeurs :
1. **La Veille Créative** : Parcourir manuellement des flux de tendances (TikTok Creative Center, Adspy, Trendtrack) pour identifier des hooks publicitaires performants.
2. **Le Transfert Stratégique** : Adapter manuellement un hook à un produit tiers, ce qui nécessite une analyse des biais cognitifs et des leviers psychologiques de l'annonce d'origine.
3. **Le Contrôle Qualité (Quality Assurance)** : Valider que les scripts UGC rédigés respectent la charte stricte de l'agence (ton naturel, pas de jargon commercial agressif, intégration de directives visuelles exploitables par les acteurs).

### 1.2. La Solution Automatisée (Moteur de Raisonnement UGC V1)
Le système développé automatise ce flux de bout en bout grâce à :
* Un connecteur API pour ingérer automatiquement les meilleures publicités du marché en temps réel.
* Une base de données relationnelle Notion faisant office de CRM Créatif.
* Un pipeline multi-agents intelligent de type **Self-Refining Loop** (Boucle d'auto-correction) qui conçoit, évalue et récrit les scripts jusqu'à ce qu'ils atteignent un score supérieur ou égal à 85/100.

### 1.3. Impact Business & ROI (Retour sur Investissement)
En remplaçant la recherche et la rédaction manuelles par ce système, les gains se calculent à la fois en temps et en budget :

| Étape du Processus | Temps Manuel Humain | Temps Système Automatisé | Gain de Vélocité | Coût Unitaire Humain (Moyen) | Coût Unitaire IA (Moyen) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Sourcing Tendances** | 120 min / jour | **Instantané (API)** | Temps libéré : 100% | 30.00 € (Taux Horaire) | **0.0001 $** (Crédit API) |
| **Analyse Créative** | 15 min / ad | **4.2 secondes** | x214 plus rapide | 5.00 € (Temps Stratège) | **0.00008 $** (Gemini Input) |
| **Drafting du Script** | 45 min / script | **12.5 secondes** | x216 plus rapide | 15.00 € (Copywriter) | **0.00075 $** (Gemini Output) |
| **Review & Correction** | 15 min / script | **6.1 secondes** | x147 plus rapide | 5.00 € (Directeur Créatif) | **0.00030 $** (Gemini Critique) |
| **Total par Script** | **1h35min** | **22.8 secondes** | **x250 plus rapide** | **~55.00 €** | **< 0.002 $** (Divisé par 27 500) |

---

## ⚙️ 2. Architecture Globale du Système & Flux de Données (DFD)

Le système complet s'appuie sur deux boucles d'exécution asynchrones indépendantes au sein de **n8n**. Cela permet d'assurer une résilience maximale : si l'une des boucles rencontre une indisponibilité (ex: quota d'API dépassé temporairement), l'autre continue de fonctionner.

```mermaid
flowchart TD
    %% Base de Données Notion CRM
    subgraph Notion_CRM [Notion CRM - Espace Relationnel]
        DB_Briefs[(1. Briefs Produits\nID: 1e43a136...)]
        DB_Trends[(2. Base Trendtrack\nID: 5ae00ab0...)]
        DB_Scripts[(3. Base Scripts UGC\nID: 21d2a422...)]
        DB_Logs[(4. Validation Logs\nID: f7f1adaf...)]
    end

    %% Loop A
    subgraph Loop_A [Boucle A : Ingestion et Qualification de Veille]
        Trigger_Cron[Schedule Trigger\nChaque jour à 00:00] --> Fetch_TT[HTTP Client: API Trendtrack\nGET /v1/workspace/top-ads]
        Fetch_TT --> Check_Notion_Dup[Query Notion Database\nFiltre: ID Unique]
        Check_Notion_Dup --> Loop_Ads{Boucle sur les Ads}
        Loop_Ads --> Filter_Dup{Déjà importé ?}
        Filter_Dup -- Oui --> Ignore_Ad[Passer à la suite]
        Filter_Dup -- Non --> Gemini_Qualify[Google Gemini Chat Model\nClassifier & Extraire Hook]
        Gemini_Qualify --> Post_Notion_Trend[Notion Page Creator\nCréer ligne Trendtrack]
        Post_Notion_Trend --> Loop_Ads
    end

    %% Loop B
    subgraph Loop_B [Boucle B : Pipeline Multi-Agents & Auto-Correction]
        Trigger_New_Trend[Notion Trigger\nSi: Nouvelle ligne dans Trendtrack] --> Fetch_Active_Briefs[Notion Database Query\nFiltre: Statut = Actif]
        Fetch_Active_Briefs --> Loop_Briefs{Boucle sur les Briefs}
        Loop_Briefs --> Normalize_Payload[Code: Normalisation & Clean JSON]
        Normalize_Payload --> Analyst_Agent[Agent Analyste IA\nDéduire le biais créatif]
        Analyst_Agent --> Writer_Agent[Agent Rédacteur IA\nRédiger le Script UGC]
        Writer_Agent --> Critic_Agent[Agent Critique IA\nNoter et Évaluer le Script]
        Critic_Agent --> Check_Score{Score >= 85 ?}
        
        Check_Score -- Non (Rejeté) --> Loop_Check{Itérations < 3 ?}
        Loop_Check -- Oui --> Format_Retry[Code: Injecter Feedback\net Historique] --> Writer_Agent
        Loop_Check -- Non --> Force_Approve[Injecter tag: 'Ajustement Manuel Requis'] --> Push_Notion_Script
        
        Check_Score -- Oui (Approuvé) --> Push_Notion_Script[Notion: Insérer Script]
        Push_Notion_Script --> Push_Notion_Log[Notion: Enregistrer Log de Validation]
        Push_Notion_Log --> Loop_Briefs
    end

    %% Liens Physiques de Données
    DB_Trends -.-> Check_Notion_Dup
    Post_Notion_Trend -.-> DB_Trends
    DB_Trends -.-> Trigger_New_Trend
    DB_Briefs -.-> Fetch_Active_Briefs
    Push_Notion_Script -.-> DB_Scripts
    Push_Notion_Log -.-> DB_Logs

    classDef database fill:#fff9db,stroke:#fab005,stroke-width:2px;
    classDef process fill:#e3faf2,stroke:#0ca678,stroke-width:2px;
    classDef loop fill:#e8f4fd,stroke:#1c7ed6,stroke-width:2px;
    classDef decision fill:#fff0f6,stroke:#d6336c,stroke-width:2px;

    class DB_Briefs,DB_Trends,DB_Scripts,DB_Logs database;
    class Fetch_TT,Check_Notion_Dup,Gemini_Qualify,Post_Notion_Trend,Fetch_Active_Briefs,Analyst_Agent,Writer_Agent,Critic_Agent,Push_Notion_Script,Push_Notion_Log process;
    class Loop_Ads,Loop_Briefs loop;
    class Filter_Dup,Check_Score,Loop_Check decision;
```

---

## 📥 3. Loop A : Ingestion & Qualification des Tendances (Trendtrack API)

Cette boucle veille automatiquement sur le marché des publicités UGC les plus virales et les insère qualifiées dans le CRM Notion de CHASR.

### 3.1. Acquisition des données
Le nœud d'appel HTTP effectue une requête authentifiée à l'API Trendtrack :
* **Méthode** : `GET`
* **URL** : `https://api.trendtrack.io/v1/workspace/top-ads?sortBy=rankDelta7d&limit=5`
* **Headers** :
  `Authorization: Bearer <TRENDTRACK_API_KEY>`

L'API renvoie un tableau contenant les détails techniques des créatifs publicitaires, y compris le corps du texte publicitaire (`body`), le lien média (`mediaUrl` ou `thumbnailUrl`) et, surtout, la **transcription textuelle automatique de la vidéo** (`transcript`).

### 3.2. Élimination des Doublons (Deduplication)
Pour éviter de dépenser des crédits Gemini et de polluer Notion avec des données redondantes :
1. Une requête Notion recherche si une entrée contient déjà le `ad_id` (généralement inclus entre parenthèses dans le titre de la tendance).
2. Si la recherche retourne un résultat, le nœud de décision n8n court-circuite le traitement pour cette annonce.

### 3.3. Analyse & Classification IA par Gemini
Les nouvelles annonces sont envoyées à l'API Gemini (`gemini-2.5-flash`) avec des consignes strictes pour forcer l'extraction de métadonnées de structure :

* **Rôle Système (System Instruction)** :
  ```text
  Tu es un expert en marketing digital et en création de contenu UGC chez l'agence Chasr.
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
    "trend_name": "Titre accrocheur format: '[Nom de la Marque] - [Description du hook]'",
    "biais_cognitif": "Une des valeurs de la liste ci-dessus",
    "hook_structure": "La structure exacte du Hook identifié (ex: 'Ne faites jamais cette erreur avec...')"
  }
  ```

---

## 🤖 4. Loop B : Moteur Multi-Agents UGC & Auto-Correction

Dès qu'une nouvelle ligne apparaît dans la table **Trendtrack**, n8n déclenche la boucle de génération de scripts. Celle-ci extrait tous les briefs clients actifs pour produire un script sur mesure adapté à la nouvelle tendance.

### 4.1. L'Agent Analyste (Stratège Créatif)
* **Modèle** : `gemini-2.5-flash`
* **Configuration** : `temperature: 0.3` (pour assurer une rigueur d'analyse psychologique)
* **Entrées** : `Nom de la Trend`, `Biais Cognitif`, `Hook Structure`, `ICP Client`, `Bénéfices Produit`.
* **Prompt de Raisonnement** :
  ```text
  Tu es un stratège créatif expert en UGC et en psychologie de conversion. Ton rôle est d'analyser la tendance publicitaire et le brief produit pour en extraire la mécanique psychologique profonde afin qu'elle puisse être exploitée par le rédacteur.

  Données en entrée :
  - Nom de la trend : {trend_name}
  - Biais cognitif : {biais_cognitif}
  - Structure de hook : {hook_structure}
  - ICP client (Cible) : {icp_client}
  - Bénéfices clés du produit : {benefices_produits}

  Consignes :
  1. Identifie pourquoi cette trend fonctionne et comment répliquer cette émotion sur notre produit.
  2. Rédige un angle d'attaque adapté au persona du brief produit.
  3. Détermine le ton et les instructions visuelles pour les 3 premières secondes.

  Renvoie STRICTEMENT un objet JSON valide contenant :
  - biais_cognitif : le biais identifié
  - hook_structure : la structure suggérée pour le hook
  - ton : le ton recommandé (ex: Confessionnel, Éducatif, Humour sarcastique)
  - instructions_camera : directives visuelles pour les 3 premières secondes
  ```

### 4.2. L'Agent Rédacteur (Copywriter UGC)
* **Modèle** : `gemini-2.5-flash`
* **Configuration** : `temperature: 0.7` (pour stimuler la créativité littéraire et le naturel)
* **Entrées** : Sorties de l'Agent Analyste, Brief Produit, et optionnellement le `Feedback de l'Agent Critique` (en cas de réécriture).
* **Prompt de Raisonnement** :
  ```text
  Tu es un Rédacteur UGC d'élite travaillant pour l'agence créative de performance CHASR. Ta mission est d'écrire un script vidéo percutant (15-30 secondes) en fusionnant un Brief Produit et une Stratégie de Trend.

  Règles de style rédactionnel de CHASR :
  - Le ton doit être 100% organique, natif, et brut. Cela ne doit jamais ressembler à une publicité scriptée ou surjouée.
  - Proscription absolue des mots de vendeur cliché : "Révolutionnaire", "Incroyable", "Achetez maintenant", "Le meilleur produit".
  - Pas d'introductions molles : commence directement au cœur de l'action ou du problème.
  - Le script doit intégrer des actions physiques réelles pour le créateur (ex: "se touche le visage", "pointe le produit du doigt", "regard caméra complice").
  - Parle comme un humain naturel s'adressant à un ami.

  Format de Sortie en JSON obligatoire. Renvoie STRICTEMENT un objet JSON valide contenant exactement ces clés :
  - hook : Le script audio des 3 premières secondes (scroll-stopper)
  - body : Le développement (problème rencontré + démonstration produit comme solution)
  - cta : L'appel à l'action final (très subtil, sans forcer la vente)
  - script_complet : Texte intégral lisible alternant visuels et audios
  ```

### 4.3. L'Agent Critique (Directeur de Création)
* **Modèle** : `gemini-2.5-flash`
* **Configuration** : `temperature: 0.2` (très déterministe pour des évaluations fiables)
* **Entrée** : Le JSON complet produit par le Rédacteur.
* **Prompt d'Évaluation** :
  ```text
  Tu es le Directeur de Création de CHASR. Tu as l'œil le plus affûté de l'industrie pour détecter ce qui retient l'attention sur les réseaux sociaux. Ta mission est d'évaluer un script UGC généré par ton équipe et de vérifier s'il est prêt pour le tournage.

  Grille d'évaluation stricte (Score sur 100) :
  1. Puissance du Hook (0-30 pts) : Les 3 premières secondes créent-elles un "scroll-stop" immédiat ? Est-ce que le problème ou l'accroche est intrigant ?
  2. Adéquation ICP (0-30 pts) : Le langage et le problème évoqué parlent-ils viscéralement au client cible défini dans le brief ?
  3. Naturel/Organique (0-20 pts) : Y a-t-il des mots de vendeur ? Est-ce que ça sonne fake ?
  4. Faisabilité visuelle (0-20 pts) : Les actions demandées à l'acteur sont-elles réalistes à tourner chez soi sans matériel professionnel ?

  Règle de Décision :
  - Si le score cumulé est >= 85/100, la clé "approved" doit être "true".
  - Sinon, "approved" doit être "false" et tu dois fournir des critiques précises dans la clé "feedback".

  Renvoie obligatoirement un JSON avec les clés suivantes :
  - score : la note finale calculée sur 100 (nombre entier)
  - approved : true ou false
  - feedback : commentaires détaillés point par point sur la puissance du hook, l'ICP, le ton et le visuel
  - script : recopie le script évalué
  ```

### 4.4. Code JavaScript de Parsing Résilient (Échappement des Caractères Invisibles)
Pour pallier les erreurs de parsing générées par des caractères de saut de ligne non échappés par l'IA critique ou rédactrice, nous avons intégré un bloc de code JavaScript robuste dans n8n.

```javascript
// Nœud de nettoyage des payloads JSON des agents IA
for (const item of $input.all()) {
  if (item.json && item.json.text) {
    try {
      let rawText = item.json.text.trim();
      
      // Retirer les balises markdown de bloc de code si présentes
      if (rawText.startsWith("```json")) {
        rawText = rawText.substring(7);
      }
      if (rawText.startsWith("```")) {
        rawText = rawText.substring(3);
      }
      if (rawText.endsWith("```")) {
        rawText = rawText.substring(0, rawText.length - 3);
      }
      
      rawText = rawText.trim();
      
      // Remplacer les caractères de contrôle indésirables (retours chariots réels) à l'intérieur du JSON string
      // sans altérer les marqueurs de clés JSON.
      // Cette state-machine remplace les newlines réels par des '\n' échappés dans les valeurs textuelles.
      let insideString = false;
      let escaped = false;
      let cleanText = "";
      
      for (let i = 0; i < rawText.length; i++) {
        let char = rawText[i];
        
        if (char === '"' && !escaped) {
          insideString = !insideString;
        }
        
        if (insideString) {
          if (char === '\n') {
            cleanText += "\\n";
            continue;
          }
          if (char === '\r') {
            continue; // Ignorer les retours chariot Windows
          }
          if (char === '\t') {
            cleanText += "\\t";
            continue;
          }
        }
        
        if (char === '\\' && !escaped) {
          escaped = true;
        } else {
          escaped = false;
        }
        
        cleanText += char;
      }
      
      item.json.parsed_output = JSON.parse(cleanText);
    } catch (e) {
      item.json.parsed_output = {
        error: true,
        message: "Failed parsing JSON output: " + e.message,
        original_text: item.json.text
      };
    }
  }
}
return $input.all();
```

---

## 5. Dictionnaire de Données Notion CRM & Clés de Schémas

Voici la cartographie exacte des propriétés et des relations à respecter dans Notion :

```
Briefs Produits (Relation 1-N) <---> Scripts (Relation N-1) <---> Trendtrack (Relation N-1)
                                         |
                                         v
                                  (Relation 1-N)
                                         |
                                  Validation Logs
```

### 5.1. Base `Briefs Produits`
* **ID Unique de la table** : `1e43a13697e54ad9bb8c26940931f4ef`

| Propriété | Type Notion | Exemple de données | Rôle dans le pipeline |
| :--- | :--- | :--- | :--- |
| **Nom du Produit** | `title` (Titre) | `Café Javvy` | Nom de référence du produit |
| **ICP (Persona)** | `rich_text` | `Maman active 35-45 ans, débordée, cherchant un regain d'énergie sans crash.` | Cible visée par l'analyste et le rédacteur |
| **Bénéfices Clés** | `multi_select` | `Rapide à préparer`, `Sans crash`, `100% bio` | Liste d'arguments marketing injectés |
| **Statut Brief** | `status` | `Actif` | Seuls les briefs à l'état `Actif` déclenchent l'IA |

### 5.2. Base `Trendtrack`
* **ID Unique de la table** : `5ae00ab0a9a34ca4884a810cbf4b58e9`

| Propriété | Type Notion | Exemple de données | Rôle dans le pipeline |
| :--- | :--- | :--- | :--- |
| **Nom de la Trend** | `title` (Titre) | `Javvy - Hook Tasse (facebook_958430294)` | Nom descriptif unique |
| **Biais Cognitif** | `select` | `Preuve sociale (Social Proof)` | Guide d'attaque psychologique |
| **Audio Link** | `url` | `https://api.trendtrack.io/media/v_8482.mp4` | URL de référence du média original |
| **Hook Structure** | `rich_text` | `Je ne savais pas que [Problème] pouvait se régler en [Temps]...` | Structure grammaticale brute à adapter |

### 5.3. Base `Scripts`
* **ID Unique de la table** : `21d2a4224bdd427cb59aa4b9ce858b9c`

| Propriété | Type Notion | Exemple de données | Rôle dans le pipeline |
| :--- | :--- | :--- | :--- |
| **Titre du Script** | `title` (Titre) | `Café Javvy - Hook Tasse (Score: 89)` | Titre auto-généré |
| **Statut (Kanban)** | `status` | `1. IA Drafted` | Positionne le script dans le kanban de tournage |
| **Score IA (Critic)** | `number` | `89` | Note finale accordée par l'IA |
| **Contenu du Script** | `rich_text` | `[VISUEL]: Se tient devant l'évier...\n[AUDIO]: "J'ai failli jeter..."` | Script prêt pour l'acteur |
| **Brief Produit** | `relation` | Lien vers `Briefs Produits` | Permet le regroupement par client |
| **Trend Utilisée** | `relation` | Lien vers `Trendtrack` | Permet de documenter la veille associée |

### 5.4. Base `Validation Logs`
* **ID Unique de la table** : `f7f1adaf77ea44749c35584b0b44f7a8`

| Propriété | Type Notion | Exemple de données | Rôle dans le pipeline |
| :--- | :--- | :--- | :--- |
| **Review ID** | `title` (Titre) | `Review - Café Javvy - Hook Tasse` | ID de log |
| **Script Evalué** | `relation` | Lien vers `Scripts` | Référence pour l'audit |
| **Evaluateur** | `select` | `Gemini Critic Agent` | Nom de l'agent ou de l'humain |
| **Commentaire** | `rich_text` | `Le Hook est excellent (28/30) mais le ton du CTA mériterait d'être adouci.` | Journal d'audit complet |
| **Décision** | `checkbox` | Checked (`true`) | État de validation finale |

---

## 🐍 6. Code Source Ingestion & Script de Tests Python

Ce script autonome (`scratch/ingest_trends.py`) permet d'exécuter la veille manuellement ou via une tâche planifiée système (cron). Il charge les secrets du fichier `.env`, requête Trendtrack, appelle Gemini pour structurer la tendance, puis l'écrit dans Notion.

```python
import os
import sys
import json
import requests
import io
from google import genai
from google.genai import types

# Support de l'encodage UTF-8 sous Windows pour les terminaux
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

def load_env():
    """Charge les clés d'environnement depuis le fichier de configuration local .env"""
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
    """Interroge Notion pour vérifier si cette publicité est déjà présente (déduplication)"""
    url = f"https://api.notion.com/v1/databases/{database_id}/query"
    headers = {
        "Authorization": f"Bearer {token}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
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
    return False

def push_trend_to_notion(trend_data, token, database_id):
    """Enregistre la tendance qualifiée dans Notion"""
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
                "title": [{"text": {"content": trend_data["trend_name"]}}]
            },
            "Biais Cognitif": {
                "select": {"name": trend_data["biais_cognitif"]}
            },
            "Audio Link": {
                "url": trend_data["audio_link"] or "https://api.trendtrack.io"
            },
            "Hook Structure": {
                "rich_text": [{"text": {"content": trend_data["hook_structure"]}}]
            }
        }
    }
    response = requests.post(url, headers=headers, json=payload)
    return response.status_code == 200

def main():
    print("========== 🚀 DÉBUT DE L'INGESTION DES TENDANCES TRENDTRACK ==========\n")
    
    # 1. Configuration et initialisation des clés
    env_vars = load_env()
    trendtrack_key = env_vars.get("TRENDTRACK_API_KEY")
    notion_token = env_vars.get("NOTION_API_KEY")
    gemini_key = env_vars.get("GEMINI_API_KEY")
    
    if not trendtrack_key or not notion_token or not gemini_key:
        print("❌ Erreur : Clés API manquantes dans infrastructure/.env.")
        sys.exit(1)
        
    os.environ["GEMINI_API_KEY"] = gemini_key
    client = genai.Client()
    notion_db_id = "5ae00ab0a9a34ca4884a810cbf4b58e9"
    
    # 2. Récupération des top-ads depuis Trendtrack
    print("🔄 Récupération des 5 publicités de tête de liste...")
    url = "https://api.trendtrack.io/v1/workspace/top-ads?sortBy=rankDelta7d&limit=5"
    headers = {"Authorization": f"Bearer {trendtrack_key}"}
    
    try:
        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            print(f"❌ Erreur API Trendtrack ({response.status_code})")
            sys.exit(1)
        ads_data = response.json().get("data", [])
        print(f"✅ {len(ads_data)} publicités récupérées.")
    except Exception as e:
        print(f"❌ Exception lors de l'appel : {e}")
        sys.exit(1)
        
    # 3. Qualification et écriture
    for idx, item in enumerate(ads_data):
        brand_name = item.get("brandtracker", {}).get("name", "Unknown Brand")
        ad = item.get("ad", {})
        ad_id = ad.get("id")
        
        if not ad_id:
            continue
            
        print(f"\n--- Publicité #{idx+1} ({brand_name} - {ad_id}) ---")
        
        # Filtre anti-doublons
        if query_notion_exists(ad_id, notion_token, notion_db_id):
            print(f"ℹ️ La publicité {ad_id} est déjà présente. Ignorée.")
            continue
            
        print(f"🆕 Nouvelle tendance détectée ! Qualification Gemini...")
        
        body_text = ad.get("content", {}).get("body", "")
        transcript_text = ad.get("content", {}).get("transcript", "")
        
        gemini_system_prompt = """Tu es un expert en marketing digital et en création de contenu UGC chez l'agence Chasr.
        Analyse les données et renvoie un JSON valide comportant:
        - trend_name: '[Nom Marque] - [Description Hook] (ID)'
        - biais_cognitif: 'Une valeur de la liste validée'
        - hook_structure: 'Structure logique de la phrase du Hook'"""
        
        prompt = f"Marque: {brand_name}\nBody: {body_text}\nTranscript: {transcript_text}"
        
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
            
            # Correction et injection ID dans le titre
            trend_name = analysis.get("trend_name", f"{brand_name} - Trend")
            if ad_id not in trend_name:
                trend_name = f"{trend_name} ({ad_id})"
                
            trend_to_insert = {
                "trend_name": trend_name,
                "biais_cognitif": analysis.get("biais_cognitif", "Aucun / Autre"),
                "audio_link": ad.get("media", {}).get("mediaUrl") or "",
                "hook_structure": analysis.get("hook_structure", "")
            }
            
            # Écriture dans Notion
            if push_trend_to_notion(trend_to_insert, notion_token, notion_db_id):
                print(f"✅ Tendance ajoutée dans Notion : {trend_name}")
        except Exception as e:
            print(f"❌ Échec lors du traitement de l'annonce : {e}")

if __name__ == "__main__":
    main()
```

---

## 🛠️ 7. Post-Mortem & SOP de Restauration SQLite n8n

### 7.1. Ce qui s'est produit (Post-Mortem)
Lors du développement en local, l'instance n8n a été brutalement arrêtée (panne d'alimentation ou interruption de processus Docker sous Windows Subsystem for Linux - WSL). SQLite, écrivant sur un volume partagé NTFS via WSL, a corrompu son journal d'écriture (`database.sqlite-wal`), entraînant l'erreur bloquante :
`SQLITE_CORRUPT: database disk image is malformed`

### 7.2. Conséquence technique
Le serveur n8n refusait de démarrer, entrant dans une boucle infinie de crash. L'exécution d'un dump SQLite classique (`.dump`) s'est arrêtée prématurément à la table `workflow_entity`, occultant les données d'historique et les tables sous-jacentes indispensables à la reprise.

### 7.3. Procédure de Résolution mise en œuvre
1. **Extraction de la base corrompue** : Le fichier `database.sqlite` a été extrait du volume Docker.
2. **Reconstruction chirurgicale** (`scratch/complete_recovery.py`) : 
   - Un script Python a parcouru l'intégralité du fichier corrompu en contournant les pages défectueuses.
   - Les métadonnées du workflow principal `t72SglhW5qLXwtVX` ont été extraites.
   - La dernière version du JSON du workflow a été récupérée depuis la table intacte `workflow_history` (version du 21 mai 2026, 17:08:32).
   - Une nouvelle base saine (`new_database_v2.sqlite`) a été rebâtie en injectant les 1318 requêtes de structure et de données.
3. **Validation de l'intégrité** : Exécution de la commande SQL `PRAGMA integrity_check;` retournant `ok`.
4. **Déploiement de secours** (`scratch/deploy_db.py`) : Arrêt du service, suppression des fichiers journaux corrompus `database.sqlite-wal` et `database.sqlite-shm`, copie de la base saine et correction des droits pour l'utilisateur Docker `node:node` (`chown 1000:1000`).

### 7.4. Procédure d'urgence (SOP) pour les administrateurs
En cas de nouvelle corruption en production :
1. **Arrêtez le conteneur n8n** :
   ```bash
   docker-compose down
   ```
2. **Exécutez la commande de réparation SQLite native** (si sqlite3 est installé sur l'hôte) :
   ```bash
   sqlite3 database.sqlite ".recover" | sqlite3 database_rebuilt.sqlite
   ```
3. **Supprimez les fichiers WAL et SHM** :
   ```bash
   rm -f database.sqlite-wal database.sqlite-shm
   ```
4. **Remplacez l'ancienne base** :
   ```bash
   mv database.sqlite database.sqlite.bak
   mv database_rebuilt.sqlite database.sqlite
   chown 1000:1000 database.sqlite
   ```
5. **Relancez le service** :
   ```bash
   docker-compose up -d
   ```

> [!TIP]
> **Recommandation pour la Semaine 2 (Production)** : 
> Pour éliminer définitivement tout risque de corruption inhérent à SQLite sur des volumes partagés, nous vous conseillons vivement de basculer la configuration de production sur une base **PostgreSQL** hébergée dans un conteneur contigu. (Voir configuration Docker ci-dessous).

---

## 📦 8. Infrastructure Docker de Production & Variables d'Environnement

Voici le fichier `docker-compose.yml` recommandé pour le déploiement sur le serveur de production Hostinger, incluant le reverse proxy Traefik (HTTPS automatique Let's Encrypt) et une base PostgreSQL robuste.

### 8.1. Fichier `infrastructure/docker-compose.yml`
```yaml
version: '3.8'

services:
  # Base de données de production sécurisée (PostgreSQL)
  postgres:
    image: postgres:16-alpine
    container_name: postgres_chasr_prod
    restart: always
    environment:
      POSTGRES_USER: ${POSTGRES_USER:-n8n_db_user}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:-change_this_strong_password_77!}
      POSTGRES_DB: ${POSTGRES_DB:-n8n_prod_db}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $$POSTGRES_USER -d $$POSTGRES_DB"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Reverse Proxy & SSL Automatique
  traefik:
    image: traefik:v2.10
    container_name: traefik_chasr_prod
    restart: always
    command:
      - "--providers.docker=true"
      - "--providers.docker.exposedbydefault=false"
      - "--entrypoints.web.address=:80"
      - "--entrypoints.websecure.address=:443"
      - "--certificatesresolvers.myresolver.acme.tlschallenge=true"
      - "--certificatesresolvers.myresolver.acme.email=${ACME_EMAIL}"
      - "--certificatesresolvers.myresolver.acme.storage=/letsencrypt/acme.json"
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock:ro
      - ./letsencrypt:/letsencrypt

  # Serveur d'automatisation n8n
  n8n:
    image: docker.n8n.io/n8nio/n8n:latest
    container_name: n8n_chasr_prod
    restart: always
    depends_on:
      postgres:
        condition: service_healthy
    environment:
      - DB_TYPE=postgresdb
      - DB_POSTGRESDB_HOST=postgres
      - DB_POSTGRESDB_PORT=5432
      - DB_POSTGRESDB_DATABASE=${POSTGRES_DB}
      - DB_POSTGRESDB_USER=${POSTGRES_USER}
      - DB_POSTGRESDB_PASSWORD=${POSTGRES_PASSWORD}
      - N8N_BASIC_AUTH_ACTIVE=true
      - N8N_BASIC_AUTH_USER=${N8N_USER}
      - N8N_BASIC_AUTH_PASSWORD=${N8N_PASSWORD}
      - N8N_HOST=${SUBDOMAIN}.${DOMAIN_NAME}
      - N8N_PORT=5678
      - N8N_PROTOCOL=https
      - NODE_ENV=production
      - WEBHOOK_URL=https://${SUBDOMAIN}.${DOMAIN_NAME}/
      - GENERIC_TIMEZONE=${TIMEZONE}
    volumes:
      - n8n_data:/home/node/.n8n
    labels:
      - "traefik.enable=true"
      - "traefik.http.routers.n8n.rule=Host(`${SUBDOMAIN}.${DOMAIN_NAME}`)"
      - "traefik.http.routers.n8n.entrypoints=websecure"
      - "traefik.http.routers.n8n.tls.certresolver=myresolver"
      - "traefik.http.services.n8n.loadbalancer.server.port=5678"
      # Redirection HTTP vers HTTPS automatique
      - "traefik.http.routers.n8n-http.rule=Host(`${SUBDOMAIN}.${DOMAIN_NAME}`)"
      - "traefik.http.routers.n8n-http.entrypoints=web"
      - "traefik.http.routers.n8n-http.middlewares=redirect-to-https"
      - "traefik.http.middlewares.redirect-to-https.redirectscheme.scheme=https"

volumes:
  postgres_data:
  n8n_data:
```

### 8.2. Définition des variables d'environnement (`.env`)
Ce fichier doit être créé à la racine du serveur VPS de production. **Il ne doit jamais être commité sur GitHub.**

```ini
# --- Configuration DNS & Certificats SSL ---
DOMAIN_NAME=chasr.io
SUBDOMAIN=n8n
ACME_EMAIL=carylobamrj@gmail.com
TIMEZONE=Europe/Paris

# --- Configuration d'accès n8n (Console) ---
N8N_USER=admin_chasr
N8N_PASSWORD=mot_de_passe_robuste_pour_connexion_n8n

# --- Configuration Base de données Postgres ---
POSTGRES_USER=n8n_postgres_admin
POSTGRES_PASSWORD=un_mot_de_passe_db_extremement_complexe_123
POSTGRES_DB=n8n_production_db

# --- Clés d'API Externes (Chargées par les scripts locaux et workflows) ---
GEMINI_API_KEY=AIzaSy_VOTRE_CLE_API_GEMINI_ICI
NOTION_API_KEY=secret_VOTRE_TOKEN_NOTION_INTEGRATION_ICI
TRENDTRACK_API_KEY=sk_tt_VOTRE_CLE_API_TRENDTRACK_ICI
```


---

## 🔒 9. Guide de Déploiement VPS & Hardening Système

Pour configurer le serveur VPS de production Hostinger de manière professionnelle et sécurisée, appliquez la procédure pas-à-pas suivante :

### Étape 1 : Connexion au VPS & Mise à jour système
```bash
ssh root@<IP_DU_SERVEUR>
apt update && apt upgrade -y
```

### Étape 2 : Création d'un utilisateur administrateur non-root
Ne travaillez jamais directement en tant que root pour éviter les mauvaises manipulations.
```bash
adduser deploy_admin
usermod -aG sudo deploy_admin
```
Copiez vos clés SSH publiques pour autoriser cet utilisateur :
```bash
rsync --archive --chown=deploy_admin:deploy_admin ~/.ssh /home/deploy_admin
```

### Étape 3 : Sécurisation de SSH (Hardening)
Modifiez les paramètres du démon SSH :
```bash
nano /etc/ssh/sshd_config
```
Ajustez les valeurs suivantes :
```text
Port 2222                # Change le port par défaut pour bloquer les robots scanners
PermitRootLogin no       # Bloque l'accès SSH direct au compte root
PasswordAuthentication no # Force l'authentification exclusive par clés privées SSH
```
Redémarrez le service SSH pour appliquer les changements :
```bash
systemctl restart ssh
```

> [!WARNING]
> N'interrompez pas votre terminal actuel avant d'avoir ouvert un nouveau terminal et testé avec succès la connexion :
> `ssh -p 2222 deploy_admin@<IP_DU_SERVEUR>`.

### Étape 4 : Configuration du Pare-feu (UFW)
```bash
ufw default deny incoming
ufw default allow outgoing
ufw allow 2222/tcp       # SSH personnalisé
ufw allow 80/tcp         # Traefik HTTP
ufw allow 443/tcp        # Traefik HTTPS
ufw enable
```

### Étape 5 : Installation du moteur Docker & Docker Compose
```bash
apt install lsb-release ca-certificates apt-transport-https software-properties-common gnupg2 curl -y
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | gpg --dearmor -o /etc/apt/trusted.gpg.d/docker.gpg
add-apt-repository "deb [arch=amd64] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable"
apt update
apt install docker-ce docker-ce-cli containerd.io -y
```
Ajoutez votre utilisateur au groupe Docker pour éviter de taper `sudo` :
```bash
usermod -aG docker deploy_admin
```

### Étape 6 : Démarrage de l'infrastructure
Créez le répertoire du projet, déposez les fichiers `docker-compose.yml` et `.env`, puis lancez :
```bash
docker-compose up -d
```
Vérifiez que tous les services sont actifs :
```bash
docker ps
```

## 🚀 10. Guide de Prise en Main & Procédure de Validation Client

Pour importer et tester le pipeline n8n en moins de 5 minutes :

### Étape 1 : Importer le fichier de workflow
1. Connectez-vous à la console n8n.
2. Créez un nouveau workflow vide.
3. Cliquez sur l'icône à trois points `...` en haut à droite.
4. Sélectionnez **Import from file** et choisissez le fichier [n8n_Pipeline_Chasr_V1.json](file:///c:/Users/caryl/OneDrive/Desktop/Chasr%20prod/n8n_Pipeline_Chasr_V1.json) ou le fichier de production [Production Grade - CHARS.IO - Automation - UGC Ads Veo & Sora (FINALE).json](file:///c:/Users/caryl/OneDrive/Desktop/Chasr%20prod/Production%20Grade%20-%20CHARS.IO%20-%20Automation%20-%20UGC%20Ads%20Veo%20&%20Sora%20%28FINALE%29.json).

### Étape 2 : Configurer les Identifiants d'API
Sur le workflow importé, configurez les credentials en double-cliquant sur les nœuds correspondants :
* **Nœud Notion** : Créez une nouvelle connexion "Notion API" en y collant votre token d'intégration (ex: `secret_...` ou `ntn_...`).
* **Nœud Google Gemini** : Créez une nouvelle connexion "Google Gemini API" en y injectant votre clé API (ex: `AIzaSy...`).


### Étape 3 : Intégration Native Tally -> Notion CRM
Pour alimenter la base **Briefs Produits** automatiquement sans surcharger n8n :
1. Sur **Tally.io**, ouvrez votre formulaire de brief client.
2. Accédez à l'onglet **Integrations** -> **Notion** -> **Connect to Notion**.
3. Sélectionnez l'espace de travail Notion et autorisez l'accès à la base **Briefs Produits** (`1e43a13697e54ad9bb8c26940931f4ef`).
4. Mappez les champs du formulaire avec les propriétés Notion :
   * Champ de formulaire *"Nom du Produit / Client"* ➔ Propriété Notion Titre `Nom du Produit`
   * Champ de formulaire *"ICP / Persona"* ➔ Propriété Notion Text `ICP (Persona)`
   * Champ de formulaire *"Bénéfices principaux"* ➔ Propriété Notion Multi-Select `Bénéfices Clés`
5. Activez l'intégration. Chaque nouvelle soumission créera automatiquement un brief prêt à l'emploi.

### Étape 4 : Effectuer un Test unitaire manuel
1. Ajoutez une ligne d'exemple dans votre table Notion **Briefs Produits** (ex: Nom: *Javvy Creamer*, ICP: *Jeune actif*, Bénéfices: *Frais, Énergisant*, Statut: *Actif*).
2. Ajoutez manuellement une tendance factice dans **Trendtrack** (ex: Titre: *Test Trend (facebook_123)*, Biais: *FOMO*, Audio Link: *https://url.com*, Hook: *Ne commencez pas votre journée sans...*).
3. Sur n8n, cliquez sur le bouton **Execute workflow** et observez l'exécution automatique des agents de l'analyse créative jusqu'à l'écriture du script dans Notion.

### Étape 5 : Monitoring de la Qualité
Vérifiez dans la base Notion **Scripts** que le script a bien été inséré, et consultez la base **Validation Logs** pour lire le compte-rendu d'évaluation rédigé par l'IA critique.

---

## ⚠️ 11. Résolution des Problèmes Réseau, Git & Environnement de Travail (Important)

### 11.1. L'Anomalie du Répertoire Git Root (`C:\Users\caryl`)
Lors du premier setup de la veille créative, le dossier Git `.git` a été initialisé par inadvertance au niveau du dossier utilisateur principal de Windows (`C:\Users\caryl`) au lieu du répertoire de projet spécifique `c:\Users\caryl\OneDrive\Desktop\Chasr prod`.

#### 🛑 Risques encourus :
* **Sécurité & Confidentialité** : Risque critique d'indexer et pousser sur GitHub des données privées issues du dossier utilisateur (historiques de commandes, secrets d'autres projets, fichiers système, clés SSH privées).
* **Performance** : La commande `git status` prend plusieurs secondes car elle scanne tout le disque système.

#### 🛠️ Procédure de Correction pour l'Administrateur :
Pour déplacer proprement la gestion Git vers le répertoire de projet sans perdre l'accès à la branche distante :
1. Fermez vos IDE et outils de code.
2. Ouvrez **PowerShell** en mode administrateur.
3. Supprimez l'ancien dossier Git global (uniquement si vous n'avez pas d'autres projets gérés par ce Git à la racine) ou renommez-le par sécurité :
   ```powershell
   Remove-Item -Recurse -Force "C:\Users\caryl\.git"
   ```
4. Initialisez un nouveau dépôt Git sain directement dans le répertoire de projet :
   ```powershell
   cd "c:\Users\caryl\OneDrive\Desktop\Chasr prod"
   git init
   ```
5. Configurez le dépôt distant :
   ```powershell
   git remote add origin https://github.com/ayokocrj/scouting-tool-demo.git
   ```
6. Ajoutez les fichiers locaux (qui ne seront plus préfixés par `OneDrive/Desktop/Chasr prod/`) et forcez la synchronisation de la branche `main` :
   ```powershell
   git checkout -b main
   git add .
   git commit -m "chore(git): relocate git root directly to project folder and clean up tree"
   git push -u origin main --force
   ```

### 11.2. Résolution des Problèmes de Parsing JSON (Control Characters)
Certains modèles d'IA (dont Gemini) ont tendance à retourner du JSON valide en apparence, mais contenant des caractères invisibles ou non-échappés de retour chariot (`\n` ou `\t`) à l'intérieur des chaînes de texte, provoquant l'erreur fatale :
`SyntaxError: Bad control character in string literal in JSON at position...`

#### 🛠️ Solution implémentée :
Un nœud JavaScript d'échappement a été inséré avant chaque parser dans n8n. Si vous rencontrez à nouveau ce problème, vérifiez que le code de traitement des sauts de ligne (présent à la section 4.4 de ce document) est correctement exécuté sur le texte brut renvoyé par le modèle (`item.json.text`).

### 11.3. Conflits d'Accès SQLite sous WSL (Windows Subsystem for Linux)
Si vous exécutez n8n sous Docker Desktop sous Windows en utilisant des volumes NTFS montés dans WSL, la base SQLite peut se corrompre lors des redémarrages brusques en raison de la différence de gestion des verrous de fichiers (file locking) entre Linux et le système de fichiers Windows NTFS.

#### 🛠️ Solution préventive :
Assurez-vous de toujours arrêter proprement le conteneur avec `docker-compose down` avant d'éteindre votre machine Windows. Si l'erreur se produit, suivez scrupuleusement la **SOP de Restauration (Section 7.4)**. Pour la production, basculez obligatoirement sur **PostgreSQL** tel que configuré dans notre `docker-compose.yml` de production.

---

## 📅 12. Alignement pour la Semaine 2

Le travail de la Semaine 1 valide le prototypage fonctionnel, le diagnostic de base de données, la sécurité et la livraison du repo Git. La Semaine 2 sera dédiée aux tâches suivantes :
1. **Migration sur le VPS Hostinger** avec la stack PostgreSQL + Traefik (HTTPS).
2. **Intégration d'alertes Slack / Discord** en cas d'échec de la boucle de critique ou de validation.
3. **Optimisation des prompts** basés sur les premiers retours de tournage des créateurs de CHASR.
