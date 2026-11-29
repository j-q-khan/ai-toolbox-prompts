# Full code: Multi Agent n8n: Build an AI Agent Team With No Code

The workflow file from this video, the values to paste when you build it by hand, and the steps to import it, written from n8n's docs (AI Agent Tool, Tools Agent, Human-in-the-loop for tools, Call n8n Workflow Tool, Chat Trigger, Chat node), n8n's node source and its own fixtures at n8n@2.49.8, and Anthropic's docs (checked 2026-11-29). The JSON was checked to parse, that every connection names a node, that each agent has one chat model and that the save sits behind Human review; it was not imported or run for this video.

### 1. agent-team-workflow.json
```
{
  "name": "Agent Team",
  "nodes": [
    {
      "parameters": {
        "options": {
          "responseMode": "responseNodes"
        }
      },
      "id": "264dfcce-eea6-411e-955d-f86c58baaf48",
      "name": "When chat message received",
      "type": "@n8n/n8n-nodes-langchain.chatTrigger",
      "typeVersion": 1.4,
      "position": [
        0,
        0
      ],
      "webhookId": "4b9c93bc-d5b6-4a9f-a8d1-68f11e080d9c"
    },
    {
      "parameters": {
        "options": {
          "systemMessage": "You are the orchestrator of a small team. You never look up weather and you never save anything yourself. For any weather question, call the Researcher tool with every city the user named. Only when the user asks to save a note, call the Writer tool and give it the Researcher's facts and what the note is for. Saving needs a person's approval first. If the Writer says the save was denied, tell the user nothing was saved and do not try again. Answer the user in two sentences or fewer.",
          "maxIterations": 5
        }
      },
      "id": "04712525-f266-495d-80d1-38e283534042",
      "name": "Orchestrator",
      "type": "@n8n/n8n-nodes-langchain.agent",
      "typeVersion": 3.1,
      "position": [
        300,
        0
      ]
    },
    {
      "parameters": {
        "model": {
          "__rl": true,
          "mode": "list",
          "value": "claude-sonnet-5-5",
          "cachedResultName": "Claude Sonnet 5.5"
        },
        "options": {}
      },
      "id": "7062916b-d225-456c-a908-bf96b0b17e1b",
      "name": "Anthropic Chat Model",
      "type": "@n8n/n8n-nodes-langchain.lmChatAnthropic",
      "typeVersion": 1.6,
      "position": [
        100,
        260
      ]
    },
    {
      "parameters": {
        "toolDescription": "Looks up today's sample weather for one or more European cities and reports, for each city, the temperature in C, the rain in mm and the conditions. Call it for any weather question. It cannot save anything.",
        "promptType": "define",
        "text": "={{ $fromAI('task', 'The cities to look up and what the user wants to know', 'string') }}",
        "options": {
          "systemMessage": "You look up today's sample weather with the Get weather tool, once for each city, with the city in lower case. Reply with one line per city: the city, the temperature in C, the rain in mm and the conditions. Never make up a value. If a city is not supported, say so.",
          "maxIterations": 5
        }
      },
      "id": "970701e4-a7a3-483b-87c9-eca4f2dec1bf",
      "name": "Researcher",
      "type": "@n8n/n8n-nodes-langchain.agentTool",
      "typeVersion": 3,
      "position": [
        340,
        260
      ]
    },
    {
      "parameters": {
        "model": {
          "__rl": true,
          "mode": "list",
          "value": "claude-sonnet-5-5",
          "cachedResultName": "Claude Sonnet 5.5"
        },
        "options": {}
      },
      "id": "6d52d85d-78b9-4212-91dc-427b6038085d",
      "name": "Anthropic Chat Model (Researcher)",
      "type": "@n8n/n8n-nodes-langchain.lmChatAnthropic",
      "typeVersion": 1.6,
      "position": [
        240,
        500
      ]
    },
    {
      "parameters": {
        "descriptionType": "manual",
        "toolDescription": "Gets today's sample weather for one European city from n8n's Mockingbird practice service: the city, the temperature in C, the rain in mm and the conditions. Supported cities, in lower case: amsterdam, athens, barcelona, bergen, berlin, bordeaux, brussels, budapest, cologne, copenhagen, dublin, edinburgh, frankfurt, geneva, gothenburg, hamburg, helsinki, krakow, lisbon, london, lyon, madrid, marseille, milan, munich, naples, nice, oslo, paris, porto, prague, rome, seville, stockholm, turin, valencia, vienna, warsaw, zurich.",
        "url": "=https://mockingbird.n8n.io/v1/weather/{{ $fromAI('city', 'One supported European city, in lower case, for example lisbon', 'string') }}",
        "options": {}
      },
      "id": "3fb9192d-cf06-493a-b520-93e83ee92be0",
      "name": "Get weather",
      "type": "n8n-nodes-base.httpRequestTool",
      "typeVersion": 4.2,
      "position": [
        460,
        500
      ]
    },
    {
      "parameters": {
        "toolDescription": "Writes one short note for Test Bakery from weather facts it is given, and saves it to the weather log. Call it only when the user asks to save a note.",
        "promptType": "define",
        "text": "={{ $fromAI('task', 'The weather facts to write about and what the note is for', 'string') }}",
        "options": {
          "systemMessage": "You write one sentence of no more than 30 words for Test Bakery, a made-up bakery, from the weather facts you are given, then save it with the Save to weather log tool. Saving needs a person's approval first. If the save is denied, reply that the note was not saved and do not try again.",
          "maxIterations": 5
        }
      },
      "id": "b12c8db1-3ce4-4d62-bd89-a2b9abd7d324",
      "name": "Writer",
      "type": "@n8n/n8n-nodes-langchain.agentTool",
      "typeVersion": 3,
      "position": [
        700,
        260
      ]
    },
    {
      "parameters": {
        "model": {
          "__rl": true,
          "mode": "list",
          "value": "claude-sonnet-5-5",
          "cachedResultName": "Claude Sonnet 5.5"
        },
        "options": {}
      },
      "id": "1e355733-0e48-4c6d-84f0-b630277d6b9d",
      "name": "Anthropic Chat Model (Writer)",
      "type": "@n8n/n8n-nodes-langchain.lmChatAnthropic",
      "typeVersion": 1.6,
      "position": [
        640,
        500
      ]
    },
    {
      "parameters": {
        "options": {}
      },
      "id": "c457b97e-3763-423a-97c9-19466c7d414a",
      "name": "Human review",
      "type": "@n8n/n8n-nodes-langchain.chatHitlTool",
      "typeVersion": 1.3,
      "position": [
        860,
        500
      ],
      "webhookId": "bd03329d-3caa-4844-93b7-5c8a23f6b9f2"
    },
    {
      "parameters": {
        "descriptionType": "manual",
        "toolDescription": "Saves one sentence about the weather as a new entry in the weather log data table, in its report column.",
        "resource": "row",
        "operation": "insert",
        "dataTableId": {
          "__rl": true,
          "mode": "name",
          "value": "weather log"
        },
        "columns": {
          "mappingMode": "defineBelow",
          "value": {
            "report": "={{ $fromAI('report', 'The one-sentence note to save', 'string') }}"
          },
          "matchingColumns": [],
          "schema": [
            {
              "id": "report",
              "displayName": "report",
              "required": false,
              "defaultMatch": false,
              "display": true,
              "type": "string",
              "canBeUsedToMatch": true
            }
          ]
        },
        "options": {}
      },
      "id": "25d2b65a-cbb8-4d92-9b0e-0281792c802c",
      "name": "Save to weather log",
      "type": "n8n-nodes-base.dataTableTool",
      "typeVersion": 1.1,
      "position": [
        860,
        740
      ]
    },
    {
      "parameters": {
        "operation": "send",
        "message": "={{ $json.output }}",
        "options": {}
      },
      "id": "b2c37114-83a7-4a5c-a416-ce69c6625c08",
      "name": "Send reply",
      "type": "@n8n/n8n-nodes-langchain.chat",
      "typeVersion": 1.3,
      "position": [
        680,
        0
      ],
      "webhookId": "6d8ec6ea-8617-461a-b66c-51fa1b5d1ba5"
    }
  ],
  "pinData": {},
  "connections": {
    "When chat message received": {
      "main": [
        [
          {
            "node": "Orchestrator",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Orchestrator": {
      "main": [
        [
          {
            "node": "Send reply",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Anthropic Chat Model": {
      "ai_languageModel": [
        [
          {
            "node": "Orchestrator",
            "type": "ai_languageModel",
            "index": 0
          }
        ]
      ]
    },
    "Researcher": {
      "ai_tool": [
        [
          {
            "node": "Orchestrator",
            "type": "ai_tool",
            "index": 0
          }
        ]
      ]
    },
    "Anthropic Chat Model (Researcher)": {
      "ai_languageModel": [
        [
          {
            "node": "Researcher",
            "type": "ai_languageModel",
            "index": 0
          }
        ]
      ]
    },
    "Get weather": {
      "ai_tool": [
        [
          {
            "node": "Researcher",
            "type": "ai_tool",
            "index": 0
          }
        ]
      ]
    },
    "Writer": {
      "ai_tool": [
        [
          {
            "node": "Orchestrator",
            "type": "ai_tool",
            "index": 0
          }
        ]
      ]
    },
    "Anthropic Chat Model (Writer)": {
      "ai_languageModel": [
        [
          {
            "node": "Writer",
            "type": "ai_languageModel",
            "index": 0
          }
        ]
      ]
    },
    "Human review": {
      "ai_tool": [
        [
          {
            "node": "Writer",
            "type": "ai_tool",
            "index": 0
          }
        ]
      ]
    },
    "Save to weather log": {
      "ai_tool": [
        [
          {
            "node": "Human review",
            "type": "ai_tool",
            "index": 0
          }
        ]
      ]
    }
  },
  "settings": {
    "executionOrder": "v1"
  }
}
```

### 2. agent-team-values.txt
```
# The values to paste while building the Agent Team by hand (n8n stable 2.49.8, checked 2026-11-29).
# Written from n8n's docs and node source. Sample data only (Mockingbird, Test Bakery).

# Orchestrator (the AI Agent node), Options, System Message:
You are the orchestrator of a small team. You never look up weather and you never save anything yourself. For any weather question, call the Researcher tool with every city the user named. Only when the user asks to save a note, call the Writer tool and give it the Researcher's facts and what the note is for. Saving needs a person's approval first. If the Writer says the save was denied, tell the user nothing was saved and do not try again. Answer the user in two sentences or fewer.

# Orchestrator, Options, Max Iterations (default 10):
5

# Researcher (AI Agent Tool), Description:
Looks up today's sample weather for one or more European cities and reports, for each city, the temperature in C, the rain in mm and the conditions. Call it for any weather question. It cannot save anything.

# Researcher, Prompt (User Message): click the stars button at the end of the box
# (Let the model define this parameter), or set it to Expression and paste
{{ $fromAI('task', 'The cities to look up and what the user wants to know', 'string') }}

# Researcher, Options, System Message:
You look up today's sample weather with the Get weather tool, once for each city, with the city in lower case. Reply with one line per city: the city, the temperature in C, the rain in mm and the conditions. Never make up a value. If a city is not supported, say so.

# Researcher, Options, Max Iterations (default 10):
5

# Writer (AI Agent Tool), Description:
Writes one short note for Test Bakery from weather facts it is given, and saves it to the weather log. Call it only when the user asks to save a note.

# Writer, Prompt (User Message): the stars button, or set it to Expression and paste
{{ $fromAI('task', 'The weather facts to write about and what the note is for', 'string') }}

# Writer, Options, System Message:
You write one sentence of no more than 30 words for Test Bakery, a made-up bakery, from the weather facts you are given, then save it with the Save to weather log tool. Saving needs a person's approval first. If the save is denied, reply that the note was not saved and do not try again.

# Writer, Options, Max Iterations (default 10):
5

# Get weather (HTTP Request tool, under the Researcher), the box called URL: set it to Expression, then paste
https://mockingbird.n8n.io/v1/weather/{{ $fromAI('city', 'One supported European city, in lower case, for example lisbon', 'string') }}

# Save to weather log (Data table tool, under Human review, under the Writer), the report column: Expression
{{ $fromAI('report', 'The one-sentence note to save', 'string') }}

# Send reply (Chat node, Send Message), the box called Message: set it to Expression, then paste
{{ $json.output }}
```

### 3. IMPORT-STEPS.txt
```
# Import the Agent Team into your own test n8n (stable 2.49.8 when checked, 2026-11-29).
# Written from n8n's and Anthropic's docs. Sample data only. Not imported or run for the video.

# 1. Make a throwaway Anthropic key (Claude Console, platform.claude.com)
#    Settings, API keys, Create key: name it n8n test, leave Linked account on yourself,
#    pick a short expiration, and choose one workspace for it.
#    Settings, Spend limits: set a low Monthly spend limit for your organization.
#    The key is shown only once. Paste it only into n8n's credential store (step 4).
#    If the key ever leaks: Disable it (reversible) or Delete it on the API keys page.
#    A team of agents uses far more tokens than one chat: keep the spend limit low.

# 2. Check the table the Writer saves to
#    In n8n: Personal, then the Data tables tab: a table named weather log with a column report.
#    No table yet? Create it: name weather log, then Add Column: report

# 3. Import the workflow
#    Download agent-team-workflow.json from this GitHub folder.
#    Or copy its text into Notepad and save it as agent-team-workflow.json,
#    with the box called Save as type set to All files.
#    Mac: in TextEdit, choose Format, Make Plain Text first, then save with the .json name.
#    In n8n: Personal, Create workflow, then the workflow menu (the three dots in the canvas header),
#    then Import from File, and choose agent-team-workflow.json
#    You'll see eleven nodes on the canvas: Orchestrator, its helpers Researcher and Writer,
#    their three Anthropic Chat Model nodes, and Get weather, Human review and Save to weather log.

# 4. Add your key to all three models
#    Open Anthropic Chat Model, Anthropic Chat Model (Researcher) and Anthropic Chat Model (Writer).
#    In each one's credential box, choose your Anthropic credential, or Create new credential
#    the first time, paste the key into API Key and save. Pick another model from the list if you want.

# 5. Test it in the editor
#    Click Open chat under the canvas and type, for example:
#    Which is drier today for Test Bakery's market stall, Lisbon or Porto? Save a note about it.
#    In the logs, the Orchestrator should call Researcher (which calls Get weather), then Writer.
#    The chat pauses on the review message: Approve saves the note, Deny cancels it.
#    Check Personal, Data tables, weather log for the new entry.
#    Leave Make Chat Publicly Available off in the Chat Trigger.
#    If a run stops on Max iterations, raise that agent's Max Iterations a little (the default is 10).
#    If the Orchestrator answers without calling a helper, make each Description more specific.

# 6. When you're done
#    Delete the key in the Claude Console (Settings, API keys).
#    Delete this workflow in n8n if you don't need it.

# Keys never go in a node, a prompt or this file. Every message and tool result goes to Anthropic
# to be answered: keep work data out unless your employer allows it.
```
