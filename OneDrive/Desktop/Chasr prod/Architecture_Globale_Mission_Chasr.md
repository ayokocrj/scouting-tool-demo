# 🚀 Architecture Système & Data Pipeline : Chasr AI Automation

**Version** : 1.0
**Statut** : VDEF (Draft de validation)
**Auteur** : Caryl Obam Ngo'o — *Fractional AI Engineer*

---

## 1. Executive Summary & Impact Business

Le présent document définit l'architecture technique complète du pipeline d'automatisation IA pour Chasr. Conçu selon les standards d'ingénierie "Enterprise-Grade", ce système ne se contente pas de lier des outils entre eux : il orchestre un **moteur de raisonnement déterministe** capable de sourcer, analyser, scripter et valider du contenu UGC de manière autonome.

### 💰 Valeur Ajoutée & ROI Projeté
1. **Vélocité Opérationnelle (10x)** : Réduction estimée de **85% du temps humain** passé sur la recherche de trends (Trendtrack), le brainstorming et la rédaction de scripts de base.
2. **Standardisation Haute-Fidélité** : Élimination des variations de qualité grâce au *Framework de Validation IA* (Self-Refining) qui garantit que chaque script respecte l'ICP et les hooks viraux.
3. **Gouvernance Centralisée** : Transformation du Notion en un véritable CRM de contenu, où chaque donnée est structurée, traçable et prête à être exécutée par l'équipe créative.

---

## 2. Diagramme de Contexte (DFD Niveau 0)

Ce diagramme illustre la vue macro du système et ses frontières. Il met en évidence la manière dont le système central (Le "Moteur d'Orchestration Chasr") interagit avec le monde extérieur.

```mermaid
flowchart LR
    %% Entités Externes
    TT[Trendtrack\n(Veille Audio/Formats)]
    Tally[Tally Forms\n(Briefs Clients)]
    Equipe[Équipe Chasr / Matthias\n(Humains dans la boucle)]
    
    %% Système Central
    SYS((Chasr AI\nAutomation\nEngine))
    
    %% Flux
    TT -- "Données de Tendance\n(Hooks, Audios)" --> SYS
    Tally -- "Contexte Produit\n& ICP Client" --> SYS
    
    SYS -- "Drafts de Scripts\n& Recommandations" --> Equipe
    Equipe -- "Validation / Refus\nFeedback" --> SYS

    classDef system fill:#1e1e2f,stroke:#4a4a6a,stroke-width:3px,color:#fff;
    classDef external fill:#f4f4f5,stroke:#a1a1aa,stroke-width:2px,color:#000;
    
    class SYS system;
    class TT,Tally,Equipe external;
```

---

## 3. Data Flow Diagram (DFD) - Niveau 1 : Le Pipeline de Scripting

Ce niveau plonge à l'intérieur du Moteur d'Orchestration pour détailler les flux de données entre les différents modules techniques (n8n, Gemini, Notion).

```mermaid
flowchart TD
    %% Entités d'Entrée
    Source1([Webhook Trendtrack])
    Source2([Webhook Tally])
    
    %% Error Handling Global
    Err[[Error Trigger n8n]] -.-> Alert1[Slack Alert: Dev Team]
    
    %% Processus
    Batch((Split In\nBatches))
    HTTP((HTTP Request\nFetch Brief))
    P1((1.0\nIngestion &\nNormalisation))
    P2((2.0\nAnalyse Créa\nAPI Gemini))
    Loop[[Loop: Self-Refine]]
    P3((3.0\nGénération\nScripts))
    P4((4.0\nFramework de\nValidation IA))
    P5((5.0\nSynchronisation\nNotion))
    Alert2[Slack Alert: Success]
    
    %% Bases de Données
    DB_Notion[(Notion CRM\nDatabases)]
    
    %% Flux
    Source1 -- "Payload Array" --> Batch
    Source2 -- "Nouveau Brief" --> DB_Notion
    
    Batch -- "Traitement x5" --> HTTP
    HTTP -- "Fetch via API" --> DB_Notion
    DB_Notion -- "Brief JSON" --> HTTP
    
    HTTP --> P1
    P1 -- "Données Set" --> P2
    P2 -- "Angles" --> Loop
    
    Loop --> P3
    P3 -- "V1 du Script" --> P4
    P4 -- "Score IA" --> Cond{Score >= 85?}
    
    Cond -- "Non (Feedback)" --> Loop
    Cond -- "Oui (Validation)" --> P5
    
    P5 -- "Création Page" --> DB_Notion
    P5 --> Alert2

    classDef process fill:#3b82f6,stroke:#1e40af,stroke-width:2px,color:#fff;
    classDef source fill:#10b981,stroke:#047857,stroke-width:2px,color:#fff;
    classDef storage fill:#f59e0b,stroke:#b45309,stroke-width:2px,color:#fff;
    classDef error fill:#ef4444,stroke:#991b1b,stroke-width:2px,color:#fff,stroke-dasharray: 5 5;
    classDef alert fill:#8b5cf6,stroke:#5b21b6,stroke-width:2px,color:#fff;
    
    class P1,P2,P3,P4,P5,Batch,HTTP,Loop process;
    class Source1,Source2 source;
    class DB_Notion storage;
    class Err error;
    class Alert1,Alert2 alert;
```

---

## 4. Architecture du Raisonnement IA (DFD Niveau 2)

L'avantage compétitif de cette architecture réside dans le **Framework de Validation IA**. Au lieu de faire un simple appel à Gemini, nous utilisons un modèle multi-agents (*Chain of Thought* & *Self-Refine*) pour s'assurer que le script est prêt pour la production.

```mermaid
sequenceDiagram
    participant N8N as n8n Orchestrator
    participant Notion as Notion API
    participant G_Analyzer as Agent Analyste
    participant G_Writer as Agent Rédacteur
    participant G_Critic as Agent Critique
    participant Slack as Slack API
    
    N8N->>Notion: 1. HTTP GET (Fetch Brief)
    Notion-->>N8N: 2. Return Brief Data
    
    N8N->>G_Analyzer: 3. Prompt (Trend + Brief)
    activate G_Analyzer
    G_Analyzer-->>N8N: 4. Angles & Hooks
    deactivate G_Analyzer
    
    loop Max 3 Iterations
        N8N->>G_Writer: 5. Prompt de Scripting
        activate G_Writer
        G_Writer-->>N8N: 6. Script Draft
        deactivate G_Writer
        
        N8N->>G_Critic: 7. Évaluation stricte
        activate G_Critic
        alt Score < 85/100
            G_Critic-->>N8N: 8a. Feedback d'erreur
            Note right of N8N: Le Loop relance le Rédacteur
        else Score >= 85/100
            G_Critic-->>N8N: 8b. Validation & Score final
            Note right of N8N: Break Loop
        end
        deactivate G_Critic
    end
    
    N8N->>Notion: 9. Création Page (VDEF)
    Notion-->>N8N: 10. HTTP 200 OK
    N8N->>Slack: 11. Alert: "Script Prêt !"
```

---

## 5. Entity-Relationship Diagram (ERD) : Notion CRM

Afin de garantir une scalabilité parfaite de la base de connaissances, le Notion est architecturé comme une véritable base de données relationnelle.

```mermaid
erDiagram
    CLIENT ||--o{ BRIEF_PRODUIT : "définit"
    BRIEF_PRODUIT ||--o{ SCRIPT : "alimente"
    TRENDTRACK_ITEM ||--o{ SCRIPT : "inspire"
    SCRIPT ||--|{ VALIDATION_LOG : "possède"
    SCRIPT ||--o{ VIDEO_GENEREE : "produit"

    CLIENT {
        string ID PK
        string Nom_Client
        string Secteur
        string Brand_Guidelines_URL
    }

    BRIEF_PRODUIT {
        string ID PK
        string Client_ID FK
        string Nom_Produit
        string ICP_Cible "Profil psychographique"
        string Features_Benefices "Liste JSON"
        string URL_Ressources "Assets visuels"
    }

    TRENDTRACK_ITEM {
        string ID PK
        string Nom_Trend
        string Audio_URL
        string Hook_Type "Ex: Negativity Bias, Curiosity"
        int Virality_Score
    }

    SCRIPT {
        string ID PK
        string Brief_ID FK
        string Trend_ID FK
        string Statut "Enum: IA_Draft, Human_Review, Ready, Shot"
        string Hook_Text
        string Body_Text
        string Call_To_Action
        string Visual_Instructions
        int AI_Confidence_Score
    }

    VALIDATION_LOG {
        string ID PK
        string Script_ID FK
        date Date_Review
        string Reviwer "Gemini_Critic ou Nom de l'humain"
        string Commentaires
        boolean Approved
    }
```

---

## 6. Architecture d'Infrastructure (Sécurité & Déploiement)

La solution repose sur une infrastructure souveraine, robuste et hautement disponible, gérée sur un VPS dédié.

### 6.1. Stack Technique
- **Serveur** : VPS Hostinger (KVM 2) sous Ubuntu 24.04 LTS.
- **Orchestration** : Docker & Docker Compose.
- **Reverse Proxy / SSL** : Traefik (Gestion automatique des certificats Let's Encrypt).
- **Core Engine** : Instance n8n self-hosted (isolée du cloud public pour la confidentialité des données clients).

### 6.2. Protocoles de Sécurité
- **Accès Serveur** : Désactivation de l'authentification par mot de passe SSH, accès exclusif par clés RSA/Ed25519.
- **Pare-feu (UFW)** : Ports restreints (Seuls 80, 443 et le port SSH modifié sont ouverts).
- **Authentification APIs** : Gestion sécurisée des *Credentials* (Clés API Gemini, Notion) directement dans le coffre-fort chiffré de n8n.

---

## 7. Prochaines Étapes Opérationnelles (Roadmap Alignment)

Ce document valide l'étape **"Rédiger le document d'architecture de la V1 du pipeline automatisé"** de la Semaine 1.

**Dès réception des clés API et accès Notion (Deadline Mardi 12/05) :**
1. **Setup VPS** : Déploiement physique de l'infrastructure détaillée à la section 6.
2. **Build n8n** : Construction des nodes pour le *DFD Niveau 1*.
3. **Prompt Engineering** : Implémentation du système Multi-Agents (Critic & Writer) détaillé dans le *DFD Niveau 2*.
