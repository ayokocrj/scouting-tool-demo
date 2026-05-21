import json
import os

def update_workflow():
    filepath = r"c:\Users\caryl\OneDrive\Desktop\Chasr prod\n8n_Pipeline_Chasr_V1.json"
    
    with open(filepath, "r", encoding="utf-8") as f:
        workflow = json.load(f)
        
    # Define new nodes to add
    new_nodes = [
        {
            "parameters": {
                "rule": {
                    "interval": [
                        {
                            "field": "hours",
                            "hoursInterval": 24
                        }
                    ]
                }
            },
            "id": "schedule-trigger-id",
            "name": "Schedule Trigger (Trendtrack Ingestion)",
            "type": "n8n-nodes-base.scheduleTrigger",
            "typeVersion": 1.1,
            "position": [
                0,
                -200
            ]
        },
        {
            "parameters": {
                "url": "https://api.trendtrack.io/v1/workspace/top-ads",
                "sendQueryParameters": True,
                "queryParametersUi": {
                    "parameterValues": [
                        {
                            "name": "sortBy",
                            "value": "rankDelta7d"
                        },
                        {
                            "name": "limit",
                            "value": "5"
                        }
                    ]
                },
                "sendHeaders": True,
                "headerParametersUi": {
                    "parameterValues": [
                        {
                            "name": "Authorization",
                            "value": "=Bearer sk_tt_25Awrm69WukoqdS9e8oEdbJg2fb47fKPayUuKVqdHrXZ3WfxXDR18tfnvRYXJenBtayrnqoYfBBdWYthiLeFD1ok"
                        }
                    ]
                },
                "options": {}
            },
            "id": "http-fetch-ads-id",
            "name": "HTTP Request (Fetch Top Ads)",
            "type": "n8n-nodes-base.httpRequest",
            "typeVersion": 4.1,
            "position": [
                200,
                -200
            ]
        },
        {
            "parameters": {
                "resource": "databasePage",
                "operation": "getAll",
                "databaseId": "5ae00ab0a9a34ca4884a810cbf4b58e9",
                "returnAll": True,
                "options": {}
            },
            "id": "notion-fetch-all-trends-id",
            "name": "Notion (Fetch All Trends)",
            "type": "n8n-nodes-base.notion",
            "typeVersion": 2.1,
            "position": [
                400,
                -200
            ]
        },
        {
            "parameters": {
                "batchSize": 1,
                "options": {}
            },
            "id": "split-loop-ads-id",
            "name": "Split In Batches (Loop Ads)",
            "type": "n8n-nodes-base.splitInBatches",
            "typeVersion": 2,
            "position": [
                600,
                -200
            ]
        },
        {
            "parameters": {
                "conditions": {
                    "number": [
                        {
                            "value1": "={{ $('Notion (Fetch All Trends)').item.map(x => x.properties['Nom de la Trend']?.title[0]?.plain_text || '').filter(t => t.includes($json.ad.id)).length }}",
                            "operation": "equal",
                            "value2": 0
                        }
                    ]
                }
            },
            "id": "if-new-trend-id",
            "name": "IF (Is New Trend)",
            "type": "n8n-nodes-base.if",
            "typeVersion": 1,
            "position": [
                800,
                -200
            ]
        },
        {
            "parameters": {
                "promptType": "define",
                "text": "=Marque : {{ $json.brandtracker.name }}\nTexte publicitaire : {{ $json.ad.content.body }}\nTranscription : {{ $json.ad.content.transcript || '' }}\nAd ID : {{ $json.ad.id }}",
                "options": {
                    "systemMessage": "Tu es un expert en marketing digital chez Chasr. Analyse cette publicité et renvoie STRICTEMENT un JSON contenant :\n- trend_name : '[Marque] - [Courte description du format ou du hook] (ad_id)' (remplace ad_id par l'ID fourni)\n- biais_cognitif : Choisis STRICTEMENT parmi ['Biais de confirmation', 'Réciprocité', 'Biais de négativité', 'Preuve sociale (Social Proof)', 'Biais de récence', 'FOMO / Rareté', 'Biais de simplicité', 'Biais de curiosité', 'Relatability', 'Aucun / Autre']\n- hook_structure : La structure exacte du hook (ex: 'Ne faites jamais cette erreur avec...')"
                }
            },
            "id": "gemini-analyze-ad-id",
            "name": "Gemini (Analyze Ad)",
            "type": "@n8n/n8n-nodes-langchain.agent",
            "typeVersion": 1,
            "position": [
                1000,
                -200
            ]
        },
        {
            "parameters": {
                "jsCode": "const analysis = JSON.parse($('Gemini (Analyze Ad)').first(0, 0).json.output);\nconst adItem = $('Split In Batches (Loop Ads)').first(0, 0).json;\nconst mediaUrl = adItem.ad.media.mediaUrl || adItem.ad.media.thumbnailUrl || 'https://api.trendtrack.io';\n\nreturn {\n  json: {\n    trend_name: analysis.trend_name,\n    biais_cognitif: analysis.biais_cognitif,\n    audio_link: mediaUrl,\n    hook_structure: analysis.hook_structure\n  }\n};"
            },
            "id": "code-format-ingestion-id",
            "name": "Code (Format Ingestion Payload)",
            "type": "n8n-nodes-base.code",
            "typeVersion": 1,
            "position": [
                1200,
                -200
            ]
        },
        {
            "parameters": {
                "resource": "databasePage",
                "operation": "create",
                "databaseId": "5ae00ab0a9a34ca4884a810cbf4b58e9",
                "propertiesUi": {
                    "propertyValues": [
                        {
                            "key": "Nom de la Trend|title",
                            "title": "={{ $json.trend_name }}"
                        },
                        {
                            "key": "Biais Cognitif|select",
                            "selectValue": "={{ $json.biais_cognitif }}"
                        },
                        {
                            "key": "Audio Link|url",
                            "urlValue": "={{ $json.audio_link }}"
                        },
                        {
                            "key": "Hook Structure|rich_text",
                            "textContent": "={{ $json.hook_structure }}"
                        }
                    ]
                }
            },
            "id": "notion-create-trend-id",
            "name": "Notion (Create Trend Page)",
            "type": "n8n-nodes-base.notion",
            "typeVersion": 2.1,
            "position": [
                1400,
                -200
            ]
        }
    ]
    
    # Add new nodes to the list
    workflow["nodes"].extend(new_nodes)
    
    # Establish new connections
    new_connections = {
        "Schedule Trigger (Trendtrack Ingestion)": {
            "main": [
                [
                    {
                        "node": "HTTP Request (Fetch Top Ads)",
                        "type": "main",
                        "index": 0
                    }
                ]
            ]
        },
        "HTTP Request (Fetch Top Ads)": {
            "main": [
                [
                    {
                        "node": "Notion (Fetch All Trends)",
                        "type": "main",
                        "index": 0
                    }
                ]
            ]
        },
        "Notion (Fetch All Trends)": {
            "main": [
                [
                    {
                        "node": "Split In Batches (Loop Ads)",
                        "type": "main",
                        "index": 0
                    }
                ]
            ]
        },
        "Split In Batches (Loop Ads)": {
            "main": [
                [
                    {
                        "node": "IF (Is New Trend)",
                        "type": "main",
                        "index": 0
                    }
                ]
            ]
        },
        "IF (Is New Trend)": {
            "main": [
                [
                    {
                        "node": "Gemini (Analyze Ad)",
                        "type": "main",
                        "index": 0
                    }
                ],
                [
                    {
                        "node": "Split In Batches (Loop Ads)",
                        "type": "main",
                        "index": 0
                    }
                ]
            ]
        },
        "Gemini (Analyze Ad)": {
            "main": [
                [
                    {
                        "node": "Code (Format Ingestion Payload)",
                        "type": "main",
                        "index": 0
                    }
                ]
            ]
        },
        "Code (Format Ingestion Payload)": {
            "main": [
                [
                    {
                        "node": "Notion (Create Trend Page)",
                        "type": "main",
                        "index": 0
                    }
                ]
            ]
        },
        "Notion (Create Trend Page)": {
            "main": [
                [
                    {
                        "node": "Split In Batches (Loop Ads)",
                        "type": "main",
                        "index": 0
                    }
                ]
            ]
        }
    }
    
    # Merge connections into existing ones
    for key, val in new_connections.items():
        workflow["connections"][key] = val
        
    # Also add the Google Gemini Chat Model connection to the new Gemini Agent
    model_connections = workflow["connections"]["Google Gemini Chat Model"]["ai_languageModel"]
    model_connections.append([
        {
            "node": "Gemini (Analyze Ad)",
            "type": "ai_languageModel",
            "index": 0
        }
    ])
    
    # Save back
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(workflow, f, indent=2, ensure_ascii=False)
        
    print("✅ Workflow n8n V1 mis à jour avec le module d'ingestion Trendtrack !")

if __name__ == "__main__":
    update_workflow()
