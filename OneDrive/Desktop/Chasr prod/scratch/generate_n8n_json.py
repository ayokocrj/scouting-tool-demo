import json
import os

workflow = {
  "name": "Chasr V2 - Enterprise UGC AI Pipeline (Notion Connected)",
  "nodes": [
    {
      "parameters": {},
      "id": "error-trigger-id",
      "name": "Error Trigger",
      "type": "n8n-nodes-base.errorTrigger",
      "typeVersion": 1,
      "position": [ 0, -200 ]
    },
    {
      "parameters": {
        "channel": "#alerts-chasr-ai",
        "text": "=🚨 CRITICAL FAILURE in Pipeline. Error: {{ $json.error.message }}"
      },
      "id": "slack-error-id",
      "name": "Slack Alert (Error)",
      "type": "n8n-nodes-base.slack",
      "typeVersion": 2,
      "position": [ 200, -200 ]
    },
    {
      "parameters": {
        "event": "databasePageAdded",
        "databaseId": "5ae00ab0a9a34ca4884a810cbf4b58e9",
        "pollTimes": {
          "item": [
            {
              "mode": "everyMinute"
            }
          ]
        }
      },
      "id": "notion-trigger-id",
      "name": "Notion Trigger (Trend Ingestion)",
      "type": "n8n-nodes-base.notionTrigger",
      "typeVersion": 1,
      "position": [ 0, 200 ],
      "credentials": {
        "notionApi": {
          "id": "placeholder-notion-cred",
          "name": "Notion Connection"
        }
      }
    },
    {
      "parameters": {
        "resource": "databasePage",
        "operation": "getAll",
        "databaseId": "1e43a13697e54ad9bb8c26940931f4ef",
        "returnAll": True,
        "options": {}
      },
      "id": "notion-fetch-briefs-id",
      "name": "Notion (Fetch Client Briefs)",
      "type": "n8n-nodes-base.notion",
      "typeVersion": 2,
      "position": [ 200, 200 ],
      "credentials": {
        "notionApi": {
          "id": "placeholder-notion-cred",
          "name": "Notion Connection"
        }
      }
    },
    {
      "parameters": {
        "batchSize": 1,
        "options": {}
      },
      "id": "split-in-batches-id",
      "name": "Split In Batches (Scalability)",
      "type": "n8n-nodes-base.splitInBatches",
      "typeVersion": 2,
      "position": [ 420, 200 ]
    },
    {
      "parameters": {
        "keepOnlySet": True,
        "values": {
          "string": [
            { "name": "trend_id", "value": "={{ $('Notion Trigger (Trend Ingestion)').json.id }}" },
            { "name": "trend_name", "value": "={{ $('Notion Trigger (Trend Ingestion)').json.properties['Nom de la Trend'].title[0].plain_text }}" },
            { "name": "biais_cognitif", "value": "={{ $('Notion Trigger (Trend Ingestion)').json.properties['Biais Cognitif'].select.name }}" },
            { "name": "hook_structure", "value": "={{ $('Notion Trigger (Trend Ingestion)').json.properties['Hook Structure'].rich_text[0].plain_text }}" },
            { "name": "brief_id", "value": "={{ $json.id }}" },
            { "name": "product_name", "value": "={{ $json.properties['Nom du Produit'].title[0].plain_text }}" },
            { "name": "icp", "value": "={{ $json.properties['ICP (Persona)'].rich_text[0].plain_text }}" },
            { "name": "benefices", "value": "={{ $json.properties['Bénéfices Clés'].multi_select.map(x => x.name).join(', ') }}" }
          ]
        }
      },
      "id": "set-normalization-id",
      "name": "Set (Data Normalization)",
      "type": "n8n-nodes-base.set",
      "typeVersion": 2,
      "position": [ 620, 200 ]
    },
    {
      "parameters": {
        "promptType": "define",
        "text": "=Trend: {{ $json.trend_name }}\nBiais: {{ $json.biais_cognitif }}\nHook Structure: {{ $json.hook_structure }}\nProduct: {{ $json.product_name }}\nICP: {{ $json.icp }}\nBénéfices: {{ $json.benefices }}",
        "options": {
          "systemMessage": "Tu es un stratège créatif expert en UGC et en algorithmes TikTok/Reels. Ton rôle est d'analyser la tendance et le brief produit pour en extraire la mécanique psychologique profonde afin qu'elle puisse être exploitée par le rédacteur.\n\nRenvoie STRICTEMENT un JSON avec les clés suivantes :\n- biais_cognitif : le biais identifié\n- hook_structure : la structure suggérée\n- ton : le ton recommandé (ex: Confessionnel, Éducatif)\n- instructions_camera : directives visuelles pour les 3 premières secondes"
        }
      },
      "id": "gemini-analyst-id",
      "name": "Gemini - Agent Analyste",
      "type": "@n8n/n8n-nodes-langchain.agent",
      "typeVersion": 1,
      "position": [ 820, 200 ]
    },
    {
      "parameters": {
        "promptType": "define",
        "text": "=Draft précédent: {{ $json.draft || 'Aucun' }}\nFeedback Critique précédent: {{ $json.feedback || 'Aucun' }}\n\nProduit: {{ $('Set (Data Normalization)').json.product_name }}\nICP: {{ $('Set (Data Normalization)').json.icp }}\nBénéfices: {{ $('Set (Data Normalization)').json.benefices }}\n\nAnalyse Trend: {{ $('Gemini - Agent Analyste').json.output }}",
        "options": {
          "systemMessage": "Tu es un Copywriter UGC d'élite travaillant pour l'agence Chasr. Ta mission est d'écrire un script vidéo percutant (15-30 secondes) en fusionnant un Brief Produit et une Stratégie de Trend. \n\nDirectives de marque :\n- Le ton doit être 100% organique et natif. Cela ne doit jamais ressembler à une publicité scriptée.\n- Pas de mots marketing bateau (\"Révolutionnaire\", \"Incroyable\", \"Achetez maintenant\").\n- Pense visuel : le script doit décrire ce que fait l'acteur autant que ce qu'il dit.\n- Parle comme un Gen Z / Millennial naturel.\n\nFormat de Sortie en JSON obligatoire :\n{\n  \"hook\": \"Le script audio des 3 premières secondes\",\n  \"body\": \"Le développement du problème et de la solution\",\n  \"cta\": \"L'appel à l'action final\",\n  \"script_complet\": \"Texte intégral alternant visuels et audios\"\n}"
        }
      },
      "id": "gemini-writer-id",
      "name": "Gemini - Agent Rédacteur",
      "type": "@n8n/n8n-nodes-langchain.agent",
      "typeVersion": 1,
      "position": [ 1050, 200 ]
    },
    {
      "parameters": {
        "promptType": "define",
        "text": "=Évalue ce script produit par le rédacteur : {{ $('Gemini - Agent Rédacteur').json.output }}",
        "options": {
          "systemMessage": "Tu es le Directeur de Création de Chasr. Tu as l'œil le plus affûté de l'industrie pour détecter ce qui retient l'attention sur les réseaux sociaux. Ta mission est d'évaluer un script UGC généré par ton équipe et de vérifier s'il est prêt pour la production.\n\nCritères d'évaluation (Score sur 100) :\n1. Puissance du Hook (0-30 pts) : Les 3 premières secondes créent-elles un \"scroll-stop\" immédiat ?\n2. Adéquation ICP (0-30 pts) : Le langage et le problème évoqué parlent-ils viscéralement au client cible ?\n3. Naturel/Organique (0-20 pts) : Y a-t-il des mots de vendeurs ? Est-ce que ça sonne faux ?\n4. Faisabilité visuelle (0-20 pts) : Les actions demandées à l'acteur sont-elles réalistes à tourner chez soi ?\n\nRenvoie obligatoirement un JSON avec les clés suivantes :\n- score : la note finale calculée sur 100 (nombre entier)\n- approved : true si le score est >= 85, sinon false\n- feedback : commentaires détaillés point par point sur la puissance du hook, l'ICP, le ton et le visuel.\n- script : recopie le script évalué"
        }
      },
      "id": "gemini-critic-id",
      "name": "Gemini - Agent Critique",
      "type": "@n8n/n8n-nodes-langchain.agent",
      "typeVersion": 1,
      "position": [ 1280, 200 ]
    },
    {
      "parameters": {
        "conditions": {
          "number": [
            {
              "value1": "={{ JSON.parse($node['Gemini - Agent Critique'].json.output).score }}",
              "operation": "largerEqual",
              "value2": 85
            }
          ]
        }
      },
      "id": "if-score-id",
      "name": "IF Score >= 85",
      "type": "n8n-nodes-base.if",
      "typeVersion": 1,
      "position": [ 1500, 200 ]
    },
    {
      "parameters": {
        "jsCode": """const criticJson = JSON.parse($node['Gemini - Agent Critique'].json.output);
const writerJson = JSON.parse($node['Gemini - Agent Rédacteur'].json.output);

return {
  json: {
    draft: writerJson.script_complet || writerJson.scenes || writerJson.body || '',
    feedback: criticJson.feedback
  }
};"""
      },
      "id": "code-format-retry-id",
      "name": "Code (Format Retry)",
      "type": "n8n-nodes-base.code",
      "typeVersion": 1,
      "position": [ 1500, 450 ]
    },
    {
      "parameters": {
        "jsCode": """const criticJson = JSON.parse($node['Gemini - Agent Critique'].json.output);
const writerJson = JSON.parse($node['Gemini - Agent Rédacteur'].json.output);
const mergeData = $('Set (Data Normalization)').json;

return {
  json: {
    product_name: mergeData.product_name,
    trend_name: mergeData.trend_name,
    brief_id: mergeData.brief_id,
    trend_id: mergeData.trend_id,
    score: criticJson.score,
    feedback: criticJson.feedback,
    script_title: `${mergeData.product_name} - ${mergeData.trend_name} (${criticJson.score}/100)`,
    script_content: `[HOOK]\\n${writerJson.hook}\\n\\n[BODY]\\n${writerJson.body}\\n\\n[CTA]\\n${writerJson.cta}\\n\\n[DÉTAIL]\\n${writerJson.script_complet || ''}`
  }
};"""
      },
      "id": "code-format-final-id",
      "name": "Code (Format Final Payload)",
      "type": "n8n-nodes-base.code",
      "typeVersion": 1,
      "position": [ 1750, 100 ]
    },
    {
      "parameters": {
        "resource": "databasePage",
        "operation": "create",
        "databaseId": "21d2a4224bdd427cb59aa4b9ce858b9c",
        "propertiesUi": {
          "propertyValues": [
            {
              "key": "Titre du Script|title",
              "title": "={{ $json.script_title }}"
            },
            {
              "key": "Statut (Kanban)|status",
              "statusValue": "1. IA Drafted"
            },
            {
              "key": "Score IA (Critic)|number",
              "numberValue": "={{ $json.score }}"
            },
            {
              "key": "Contenu du Script|rich_text",
              "textContent": "={{ $json.script_content }}"
            },
            {
              "key": "Brief Produit|relation",
              "relationValue": [
                "={{ $json.brief_id }}"
              ]
            },
            {
              "key": "Trend Utilisée|relation",
              "relationValue": [
                "={{ $json.trend_id }}"
              ]
            }
          ]
        }
      },
      "id": "notion-push-script-id",
      "name": "Notion (Push Script VDEF)",
      "type": "n8n-nodes-base.notion",
      "typeVersion": 2,
      "position": [ 2000, 100 ],
      "credentials": {
        "notionApi": {
          "id": "placeholder-notion-cred",
          "name": "Notion Connection"
        }
      }
    },
    {
      "parameters": {
        "resource": "databasePage",
        "operation": "create",
        "databaseId": "f7f1adaf77ea44749c35584b0b44f7a8",
        "propertiesUi": {
          "propertyValues": [
            {
              "key": "Review ID|title",
              "title": "=Review - {{ $('Code (Format Final Payload)').json.script_title }}"
            },
            {
              "key": "Script Evalué|relation",
              "relationValue": [
                "={{ $json.id }}"
              ]
            },
            {
              "key": "Evaluateur|select",
              "selectValue": "Gemini Critic Agent"
            },
            {
              "key": "Commentaire|rich_text",
              "textContent": "={{ $('Code (Format Final Payload)').json.feedback }}"
            },
            {
              "key": "Décision|checkbox",
              "checkboxValue": True
            }
          ]
        }
      },
      "id": "notion-push-log-id",
      "name": "Notion (Push Validation Log)",
      "type": "n8n-nodes-base.notion",
      "typeVersion": 2,
      "position": [ 2250, 100 ],
      "credentials": {
        "notionApi": {
          "id": "placeholder-notion-cred",
          "name": "Notion Connection"
        }
      }
    },
    {
      "parameters": {
        "channel": "#production",
        "text": "=✅ Nouveau script prêt pour le client ! Score IA : {{ $('Code (Format Final Payload)').json.score }}"
      },
      "id": "slack-success-id",
      "name": "Slack Alert (Success)",
      "type": "n8n-nodes-base.slack",
      "typeVersion": 2,
      "position": [ 2500, 100 ]
    },
    {
      "parameters": {
        "modelName": "gemini-2.5-flash",
        "options": {}
      },
      "id": "gemini-model-id",
      "name": "Google Gemini Chat Model",
      "type": "@n8n/n8n-nodes-langchain.lmChatGoogleGemini",
      "typeVersion": 1,
      "position": [ 950, 450 ],
      "credentials": {
        "googleGeminiApi": {
          "id": "placeholder-gemini-cred",
          "name": "Google Gemini API Connection"
        }
      }
    }
  ],
  "connections": {
    "Error Trigger": {
      "main": [
        [
          {
            "node": "Slack Alert (Error)",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Notion Trigger (Trend Ingestion)": {
      "main": [
        [
          {
            "node": "Notion (Fetch Client Briefs)",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Notion (Fetch Client Briefs)": {
      "main": [
        [
          {
            "node": "Split In Batches (Scalability)",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Split In Batches (Scalability)": {
      "main": [
        [
          {
            "node": "Set (Data Normalization)",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Set (Data Normalization)": {
      "main": [
        [
          {
            "node": "Gemini - Agent Analyste",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Gemini - Agent Analyste": {
      "main": [
        [
          {
            "node": "Gemini - Agent Rédacteur",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Gemini - Agent Rédacteur": {
      "main": [
        [
          {
            "node": "Gemini - Agent Critique",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Gemini - Agent Critique": {
      "main": [
        [
          {
            "node": "IF Score >= 85",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "IF Score >= 85": {
      "main": [
        [
          {
            "node": "Code (Format Final Payload)",
            "type": "main",
            "index": 0
          }
        ],
        [
          {
            "node": "Code (Format Retry)",
            "type": "main",
            "index": 1
          }
        ]
      ]
    },
    "Code (Format Retry)": {
      "main": [
        [
          {
            "node": "Gemini - Agent Rédacteur",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Code (Format Final Payload)": {
      "main": [
        [
          {
            "node": "Notion (Push Script VDEF)",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Notion (Push Script VDEF)": {
      "main": [
        [
          {
            "node": "Notion (Push Validation Log)",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Notion (Push Validation Log)": {
      "main": [
        [
          {
            "node": "Slack Alert (Success)",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Google Gemini Chat Model": {
      "ai_languageModel": [
        [
          {
            "node": "Gemini - Agent Analyste",
            "type": "ai_languageModel",
            "index": 0
          }
        ],
        [
          {
            "node": "Gemini - Agent Rédacteur",
            "type": "ai_languageModel",
            "index": 0
          }
        ],
        [
          {
            "node": "Gemini - Agent Critique",
            "type": "ai_languageModel",
            "index": 0
          }
        ]
      ]
    }
  },
  "active": False,
  "settings": {}
}

output_path = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\n8n_Pipeline_Chasr_V1.json"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(workflow, f, indent=2, ensure_ascii=False)
print("SUCCESS: JSON workflow generated at", output_path)
