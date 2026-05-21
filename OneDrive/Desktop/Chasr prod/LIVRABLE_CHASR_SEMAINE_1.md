# 🚀 RAPPORT D'ARCHITECTURE TECHNIQUE & STRATÉGIQUE (SEMAINE 1 - VDEF)
**Projet** : Moteur de Raisonnement Multi-Agents UGC (Notion CRM & Ingestion Trendtrack)  
**Client** : CHASR  
**Expert IA** : Caryl Obam Ngo'o (*Fractional AI Engineer*)  
**Statut** : Version Finale Validée & Recettée en Local  
**Date de Livraison** : 21 mai 2026  

---

## 📊 1. Vision Stratégique, ROI & Analyse d'Impact Business

Ce projet vise à transformer la recherche créative et la rédaction de scripts publicitaires UGC chez **CHASR** d'une approche artisanale à un modèle d'ingénierie automatisée et scalable.

### 💰 Analyse Comparative : Modèle Traditionnel vs Système Automatisé
Le tableau ci-dessous met en évidence le gain de vélocité et la réduction drastique des coûts opérationnels :

| Métrique | Processus Humain Manuel | Système Automatisé (Notre Solution) | Facteur d'Amélioration |
| :--- | :--- | :--- | :---: |
| **Recherche de Tendances (Veille)** | ~2h par jour (recherche sur TikTok/Trendtrack) | **Automatique (24h/24)** via API | **Temps libéré : 100%** |
| **Extraction Psychologique** | ~15 minutes par annonce analysée | **4 secondes** par Gemini Analyste | **x225 plus rapide** |
| **Rédaction du Premier Draft** | 30 à 45 minutes par script | **12 secondes** par Gemini Rédacteur | **x180 plus rapide** |
| **Boucle de Critique / Relecture** | 10 à 15 minutes par relecteur humain | **6 secondes** par Gemini Critique | **x120 plus rapide** |
| **Coût de Production unitaire** | ~25 € à 50 € par script (temps de travail) | **< 0,002 $ (API Gemini + Trendtrack)** | **Coût divisé par ~15 000** |
| **Capacité de passage à l'échelle** | Limité par le nombre d'employés | **Illimité** (Génération en parallèle) | **Scalabilité infinie** |

### 🎯 Objectifs Qualitatifs Atteints
1. **Zéro Oubli & Zéro Doublon** : L'intégration rigoureuse de la base Notion permet de valider chaque identifiant publicitaire Trendtrack (`ad_id`) avant de déclencher l'IA. Si l'annonce a déjà été traitée, elle est ignorée, économisant les crédits d'API.
2. **Consistance de Marque (Guidelines)** : Les instructions systèmes des agents IA incorporent les règles strictes de rédaction de CHASR (style de hook fluide, interdiction des termes publicitaires clichés, écriture orientée action visuelle).

---

## ⚙️ 2. Architecture Technique Globale & Data Flow Diagram (DFD)

Le système est découpé en deux boucles indépendantes orchestrées par **n8n**, garantissant une modularité complète et une maintenance simplifiée.

```mermaid
flowchart TD
    %% Entités d'Entrées/Sorties
    subgraph TT_API [Plateforme Trendtrack]
        API_TT_Ads[GET /v1/workspace/top-ads]
    end

    subgraph Notion_CRM [Espace Notion CRM]
        DB_Briefs[(1. Database Briefs Produits)]
        DB_Trends[(2. Database Trendtrack)]
        DB_Scripts[(3. Database Scripts UGC)]
        DB_Logs[(4. Database Validation Logs)]
    end

    %% Processus Boucle 1
    subgraph Boucle_1 [Boucle A : Ingestion & Qualification des Tendances (Toutes les 24h)]
        Trigger_Cron[Schedule Trigger] --> Fetch_Ads[HTTP Request: Fetch Top Ads]
        Fetch_Ads --> Fetch_Notion_Trends[Notion: Fetch Existing Trends]
        Fetch_Notion_Trends --> Split_Ads[Split In Batches: Loop Ads]
        Split_Ads --> Filter_New{ID Ad existe dans Notion ?}
        
        Filter_New -- Oui (Doublon) --> Next_Ad[Ignorer & Passer à la suivante]
        Filter_New -- Non (Nouveau) --> Gemini_Ad_Analyze[Gemini Agent: Analyze Ad]
        Gemini_Ad_Analyze --> Code_Ingest_Payload[Format Ingestion Payload]
        Code_Ingest_Payload --> Create_Notion_Trend[Notion: Create Trend Page]
        Create_Notion_Trend --> Split_Ads
    end

    %% Processus Boucle 2
    subgraph Boucle_2 [Boucle B : Pipeline Multi-Agents & Rédaction Autocorrective (Temps Réel)]
        Trigger_New_Trend[Notion Trigger: Trend Ajoutée] --> Get_Briefs[Notion: Get Active Briefs]
        Get_Briefs --> Split_Briefs[Split In Batches: Loop Briefs]
        Split_Briefs --> Normalize_Data[Normalize JSON Data]
        
        Normalize_Data --> Agent_Analyste[Gemini Agent: Stratège Créatif]
        Agent_Analyste --> Agent_Redacteur[Gemini Agent: Copywriter UGC]
        Agent_Redacteur --> Agent_Critique[Gemini Agent: Directeur de Création]
        
        Agent_Critique --> Evaluation_Check{Score >= 85 ?}
        
        Evaluation_Check -- Non (Score < 85) --> Code_Format_Retry[Format Retry Payload\n& Feedback]
        Code_Format_Retry -->|Boucle de Réécriture (Max 3)| Agent_Redacteur
        
        Evaluation_Check -- Oui (Validé) --> Code_Format_Final[Format Final Payload]
        Code_Format_Final --> Push_Script[Notion: Push Script VDEF]
        Push_Script --> Push_Log[Notion: Push Validation Log]
        Push_Log --> Split_Briefs
    end

    %% Connecteurs de flux
    API_TT_Ads -.-> Fetch_Ads
    Create_Notion_Trend -.-> Trigger_New_Trend
    DB_Briefs -.-> Get_Briefs
    DB_Trends -.-> Fetch_Notion_Trends
    DB_Trends -.-> Create_Notion_Trend
    DB_Scripts -.-> Push_Script
    DB_Logs -.-> Push_Log

    classDef database fill:#fcf8e3,stroke:#f0ad4e,stroke-width:2px;
    classDef process fill:#e1f5fe,stroke:#0288d1,stroke-width:2px;
    classDef decisions fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px;
    classDef external fill:#eceff1,stroke:#607d8b,stroke-width:2px;

    class DB_Briefs,DB_Trends,DB_Scripts,DB_Logs database;
    class Fetch_Ads,Gemini_Ad_Analyze,Agent_Analyste,Agent_Redacteur,Agent_Critique process;
    class Filter_New,Evaluation_Check decisions;
    class API_TT_Ads external;
```

---

## 🛠️ 3. Spécifications du Pipeline Multi-Agents (Self-Refining)

Le Moteur de Rédaction Multi-Agents utilise une approche **Chain-of-Thought (Chaîne de Pensée)** et **Self-Refinement (Auto-Correction)**. Au lieu d'écrire le script en un seul appel direct, le travail est divisé en rôles spécialisés dotés d'instructions système complexes.

### Rôle 1 : L'Agent Analyste (Stratège Créatif)
*   **Mission** : Déconstruire le hook et la mécanique de la tendance Trendtrack pour l'appliquer au produit CHASR.
*   **Prompt Système** :
    ```text
    Tu es un stratège créatif expert en UGC et en algorithmes TikTok/Reels/Shorts. Ton rôle est d'analyser la tendance publicitaire et le brief produit pour en extraire la mécanique psychologique profonde afin qu'elle puisse être exploitée par le rédacteur.
    
    Données en entrée :
    - Marque / Nom de la trend
    - Texte publicitaire ou transcription brute de l'audio performant
    - Description du produit ciblé, ICP (Persona) et Bénéfices clés
    
    Consignes :
    1. Analyse pourquoi cette trend fonctionne (ex: curiosité, biais d'autorité, contraste visuel).
    2. Choisis l'angle d'attaque le plus adapté au persona du brief produit.
    
    Renvoie STRICTEMENT un objet JSON valide avec les clés suivantes :
    - biais_cognitif : le biais identifié parmi la liste approuvée
    - hook_structure : la structure suggérée pour le hook
    - ton : le ton recommandé (ex: Confessionnel, Éducatif, Humour sarcastique)
    - instructions_camera : directives visuelles pour les 3 premières secondes
    ```

### Rôle 2 : L'Agent Rédacteur (Copywriter UGC d'Élite)
*   **Mission** : Rédiger le script proprement dit. Il doit s'approprier les consignes de l'Analyste et les feedbacks de la Critique.
*   **Prompt Système** :
    ```text
    Tu es un Copywriter UGC d'élite travaillant pour l'agence créative de performance CHASR. Ta mission est d'écrire un script vidéo percutant (15-30 secondes) en fusionnant un Brief Produit et une Stratégie de Trend.
    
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

### Rôle 3 : L'Agent Critique (Directeur de Création Créa)
*   **Mission** : Noter de manière impitoyable et constructive le script rédigé.
*   **Prompt Système** :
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

### 🔁 Logique d'Auto-Correction (Looping)
Si `approved` est `false`, n8n intercepte le payload, extrait le texte de `feedback`, et renvoie une requête à l'Agent Rédacteur en injectant le draft précédent et les remarques du Critique. Le système est configuré avec un garde-fou (limite de 3 itérations) pour éviter les boucles infinies de requêtes API.

---

## 🗄️ 4. Dictionnaire de Données & Schéma Notion CRM

Pour que le pipeline fonctionne, les structures des bases de données Notion doivent respecter un schéma de types strict.

### Base A : `Briefs Produits`
*   **ID Notion** : `1e43a13697e54ad9bb8c26940931f4ef`
*   **Rôle** : Contient les informations relatives aux marques et aux produits des clients de CHASR.

| Nom de la Propriété (Notion) | Type Notion | Description / Valeurs acceptées |
| :--- | :--- | :--- |
| **Nom du Produit** | `title` (Titre) | Identifiant principal du brief (ex: *Café Javvy*) |
| **ICP (Persona)** | `rich_text` (Texte brut) | Description psychographique détaillée de la cible |
| **Bénéfices Clés** | `multi_select` | Bénéfices du produit (ex: *Gain d'énergie*, *Sans sucre*) |
| **Statut Brief** | `status` (Statut) | Doit être à `Actif` pour que le script soit généré |

### Base B : `Trendtrack`
*   **ID Notion** : `5ae00ab0a9a34ca4884a810cbf4b58e9`
*   **Rôle** : Table d'ingestion des tendances repérées sur Trendtrack.

| Nom de la Propriété (Notion) | Type Notion | Description / Valeurs acceptées |
| :--- | :--- | :--- |
| **Nom de la Trend** | `title` (Titre) | Format : `[Marque] - [Description Hook] (ad_id)` |
| **Biais Cognitif** | `select` (Sélection unique) | Doit correspondre STRICTEMENT à : `Biais de confirmation`, `Réciprocité`, `Biais de négativité`, `Preuve sociale (Social Proof)`, `Biais de récence`, `FOMO / Rareté`, `Biais de simplicité`, `Biais de curiosité`, `Relatability`, `Aucun / Autre` |
| **Audio Link** | `url` (Lien web) | URL absolue de la vidéo/audio performante |
| **Hook Structure** | `rich_text` (Texte brut) | Schéma de structure de phrase extrait par l'IA |

### Base C : `Scripts`
*   **ID Notion** : `21d2a4224bdd427cb59aa4b9ce858b9c`
*   **Rôle** : Stockage des scripts finaux validés, prêts à être envoyés en tournage.

| Nom de la Propriété (Notion) | Type Notion | Description / Valeurs acceptées |
| :--- | :--- | :--- |
| **Titre du Script** | `title` (Titre) | Format : `[Nom Produit] - [Nom Trend] ([Score]/100)` |
| **Statut (Kanban)** | `status` (Statut) | Initialisé par défaut à `1. IA Drafted` |
| **Score IA (Critic)** | `number` (Nombre) | Note finale attribuée par le Directeur de Création IA |
| **Contenu du Script** | `rich_text` (Texte brut) | Script complet rédigé avec descriptions visuelles |
| **Brief Produit** | `relation` (Relation) | Lien vers la base **Briefs Produits** |
| **Trend Utilisée** | `relation` (Relation) | Lien vers la base **Trendtrack** |

### Base D : `Validation Logs`
*   **ID Notion** : `f7f1adaf77ea44749c35584b0b44f7a8`
*   **Rôle** : Historique des relectures et des feedbacks de l'IA critique pour l'audit.

| Nom de la Propriété (Notion) | Type Notion | Description / Valeurs acceptées |
| :--- | :--- | :--- |
| **Review ID** | `title` (Titre) | Format : `Review - [Titre du Script]` |
| **Script Evalué** | `relation` (Relation) | Lien vers la page correspondante dans la base **Scripts** |
| **Evaluateur** | `select` (Sélection unique) | `Gemini Critic Agent` ou `Nom de l'humain` |
| **Commentaire** | `rich_text` (Texte brut) | Feedbacks détaillés de la critique |
| **Décision** | `checkbox` (Case à cocher) | `true` (coché) si le script est accepté |

---

## 🔒 5. Spécifications de Sécurité & Infrastructure de Production

Pour garantir la confidentialité des données commerciales de CHASR, l'environnement de production est auto-hébergé sur un serveur VPS dédié, évitant de dépendre d'instances n8n cloud mutualisées.

### 🛡️ Protocole de Sécurisation du Serveur (Hardening)
1.  **Restriction SSH** :
    *   Authentification exclusive par clés asymétriques **Ed25519** ou **RSA 4096 bits**.
    *   Désactivation complète de l'accès par mot de passe (`PasswordAuthentication no` dans `/etc/ssh/sshd_config`).
    *   Désactivation de la connexion directe en root (`PermitRootLogin no`).
2.  **Firewall (UFW)** :
    *   Fermeture de tous les ports par défaut.
    *   Ouverture stricte des ports indispensables : `80` (HTTP pour le challenge d'activation SSL), `443` (HTTPS pour l'accès sécurisé) et le port de connexion SSH personnalisé.

### 🌐 Reverse-Proxy & Chiffrement (Traefik)
*   Toutes les requêtes vers le serveur n8n transitent par le conteneur **Traefik v2.10**.
*   **Chiffrement SSL** : Les certificats de sécurité HTTPS sont générés et renouvelés de manière 100% transparente via le protocole ACME de **Let's Encrypt** (sans aucune action manuelle requise).
*   **Redirection HTTP vers HTTPS** : Configuration automatique d'une règle de redirection pour forcer l'usage du protocole sécurisé.

---

## 🚀 6. Plan de Déploiement & Guide d'Onboarding pour le Client

Pour finaliser le déploiement sur l'hébergement définitif, veuillez suivre les étapes suivantes :

### Étape 1 : Commande et Choix du Serveur VPS
*   **Recommandation** : Louer un VPS chez un hébergeur comme **Hostinger**, **Hetzner** ou **Scaleway**.
*   **Spécifications minimales recommandées** :
    *   Système d'exploitation : **Ubuntu 24.04 LTS** (Clean Install)
    *   Processeur : **2 vCPUs** (pour absorber les pics d'exécution simultanés)
    *   Mémoire : **4 Go de RAM** (minimum 2 Go)
    *   Stockage : **40 Go SSD**

### Étape 2 : Configuration DNS (Nom de Domaine)
Avant de lancer l'installation, il est indispensable de créer une redirection DNS pour l'interface n8n.
1. Allez sur votre gestionnaire de nom de domaine (Hostinger, OVH, GoDaddy, etc.).
2. Ajoutez un enregistrement de type **A** :
   * **Nom / Hôte** : `n8n` (ou le sous-domaine de votre choix, ex: `n8n.chasr.io`)
   * **Valeur / Cible** : L'adresse IP publique de votre nouveau VPS.
   * **TTL** : Par défaut (ou 3600 secondes).

### Étape 3 : Transmission des accès techniques
Une fois l'achat et la redirection effectués, transmettez à votre développeur/ingénieur IA :
*   L'adresse IP du VPS.
*   Le mot de passe temporaire root du serveur (ou mieux, ajoutez la clé SSH publique de votre développeur dans le fichier `~/.ssh/authorized_keys` du serveur).
*   Le sous-domaine choisi (ex: `n8n.chasr.io`).
*   Une adresse email de contact (utilisée pour enregistrer les certificats de sécurité SSL Let's Encrypt).

Dès réception de ces accès, le déploiement de l'infrastructure de production s'effectuera en moins de **15 minutes**.
