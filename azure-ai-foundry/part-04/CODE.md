# Full code: Azure AI Foundry RAG With Azure AI Search (Foundry IQ): Chat With Your Documents

The index-and-query script, written from Microsoft Learn's Foundry IQ, vector search, embeddings and "Connect a Foundry IQ (Azure AI Search) index to Foundry agents" pages (checked 2026-11-30). It was not run for this video; it was only checked with `python -m py_compile`.

### 1. test_bakery_index.py
```
# test_bakery_index.py: build a small Foundry IQ (Azure AI Search) index from three made-up Test Bakery documents,
#   run one hybrid search on it, then (if you set three more variables) ask an agent that uses the index as a tool.
# Test only, dummy data. Written from Microsoft Learn's Foundry IQ, vector search, embeddings and
#   "Connect a Foundry IQ (Azure AI Search) index to Foundry agents" pages (checked 2026-11-30); not run for the video.
# To save it: paste into Notepad, set the box called Save as type to All files, save as test_bakery_index.py.
#   On a Mac: TextEdit, Format, Make Plain Text, then save.
# You need first: Python 3.10 or newer, the Azure CLI, a Foundry IQ search service (the Free tier is enough),
#   and an embedding model deployed in your Foundry project (Microsoft's examples use text-embedding-3-small).
# Install once (PowerShell on Windows, Terminal on Mac):
#   pip install "azure-search-documents>=12.1.0" "azure-ai-projects>=2.3.0" azure-identity openai
# Sign in once:  az login
#   (if the embedding call returns 403, Microsoft's embeddings page says your sign-in needs the
#    Cognitive Services OpenAI User role on the Foundry resource)
# Set these environment variables first. The search endpoint is on the search service's Overview page in the
#   Azure portal, and the admin key is under Settings, then Keys, Manage admin keys. Never put the key in this file.
#   FOUNDRY_OPENAI_ENDPOINT below has the shape Microsoft's embeddings page shows (for an Azure OpenAI
#   resource); putting your Foundry resource's name in it is our reading. A 404 means check it ends /openai/v1/.
#   PowerShell:  $Env:SEARCH_ENDPOINT = "https://YOUR-SEARCH-SERVICE.search.windows.net"
#                $Env:SEARCH_ADMIN_KEY = "paste-one-admin-key-here"
#                $Env:FOUNDRY_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
#                $Env:EMBEDDING_DEPLOYMENT = "text-embedding-3-small"
#   Mac:         export SEARCH_ENDPOINT="https://YOUR-SEARCH-SERVICE.search.windows.net"
#                export SEARCH_ADMIN_KEY="paste-one-admin-key-here"
#                export FOUNDRY_OPENAI_ENDPOINT="https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
#                export EMBEDDING_DEPLOYMENT="text-embedding-3-small"
# Optional, for the agent step (first add a Foundry IQ connection in the Foundry portal:
#   Manage, then Project details, Connected resources, Add connection, Foundry IQ):
#   PowerShell:  $Env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
#                $Env:FOUNDRY_MODEL_DEPLOYMENT = "gpt-5-mini"
#                $Env:SEARCH_CONNECTION_NAME = "YOUR-CONNECTION-NAME"
#   Mac:         export FOUNDRY_PROJECT_ENDPOINT="https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
#                export FOUNDRY_MODEL_DEPLOYMENT="gpt-5-mini"
#                export SEARCH_CONNECTION_NAME="YOUR-CONNECTION-NAME"
# Then run:  python test_bakery_index.py
# Running it again replaces the index with the same three documents and adds a new version of the agent.
# Clean up when you're done: delete the agent in the Foundry portal (Build, then Agents), and delete the
#   index (or the whole search service) in the Azure portal. A Basic or higher service bills every hour it exists.
import os
import sys
import time

from azure.core.credentials import AzureKeyCredential
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from azure.search.documents import SearchClient
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    HnswAlgorithmConfiguration,
    SearchableField,
    SearchField,
    SearchFieldDataType,
    SearchIndex,
    SimpleField,
    VectorSearch,
    VectorSearchProfile,
)
from azure.search.documents.models import VectorizedQuery
from openai import OpenAI

NEEDED = ("SEARCH_ENDPOINT", "SEARCH_ADMIN_KEY", "FOUNDRY_OPENAI_ENDPOINT", "EMBEDDING_DEPLOYMENT")
missing = [n for n in NEEDED if not os.environ.get(n)]
if missing:
    sys.exit("Set these environment variables first: " + ", ".join(missing))

INDEX_NAME = "test-bakery-docs"
QUESTION = "What time does Test Bakery open on Sundays?"

# Three made-up documents. Each has a url field, because Microsoft says citations need one to show a link.
DOCS = [
    {
        "id": "hours",
        "title": "Test Bakery opening times",
        "url": "https://example.com/test-bakery/opening-times",
        "content": "Test Bakery opens Monday to Saturday from 7 a.m. to 6 p.m., and on Sundays from 8 a.m. to 2 p.m.",
    },
    {
        "id": "sourdough",
        "title": "Test Bakery sourdough recipe",
        "url": "https://example.com/test-bakery/sourdough",
        "content": "Sourdough loaf: 500 g bread flour, 350 g water, 100 g starter, 10 g salt. Rest, fold, prove overnight, bake at 240 C for 40 minutes.",
    },
    {
        "id": "faq",
        "title": "Test Bakery questions and answers",
        "url": "https://example.com/test-bakery/faq",
        "content": "Do you sell wheat-free bread? Yes, a seeded wheat-free loaf is baked every Friday. Orders for cakes need two days' notice.",
    },
]

# Sign-in for the embedding model comes from az login: no key in this file.
credential = DefaultAzureCredential()
embedder = OpenAI(
    base_url=os.environ["FOUNDRY_OPENAI_ENDPOINT"],
    api_key=get_bearer_token_provider(credential, "https://ai.azure.com/.default"),
)


def embed(texts):
    """Turn each text into an embedding: a vector of numbers that represents its meaning."""
    result = embedder.embeddings.create(model=os.environ["EMBEDDING_DEPLOYMENT"], input=texts)
    return [item.embedding for item in result.data]


vectors = embed([doc["content"] for doc in DOCS])
dimensions = len(vectors[0])  # the vector field must match the model's output size

# The search service's admin key is read from the environment and never printed.
search_key = AzureKeyCredential(os.environ["SEARCH_ADMIN_KEY"])

# 1. Create (or replace) the index: text fields for keyword search, one vector field for vector search.
index_client = SearchIndexClient(os.environ["SEARCH_ENDPOINT"], search_key)
index = SearchIndex(
    name=INDEX_NAME,
    fields=[
        SimpleField(name="id", type=SearchFieldDataType.STRING, key=True),
        SearchableField(name="title", type=SearchFieldDataType.STRING),
        SearchableField(name="content", type=SearchFieldDataType.STRING),
        SimpleField(name="url", type=SearchFieldDataType.STRING),
        SearchField(
            name="content_vector",
            type=SearchFieldDataType.Collection(SearchFieldDataType.SINGLE),
            searchable=True,
            vector_search_dimensions=dimensions,
            vector_search_profile_name="test-bakery-profile",
        ),
    ],
    vector_search=VectorSearch(
        algorithms=[HnswAlgorithmConfiguration(name="test-bakery-hnsw")],
        profiles=[VectorSearchProfile(name="test-bakery-profile", algorithm_configuration_name="test-bakery-hnsw")],
    ),
)
index_client.create_or_update_index(index)
print(f"Index ready: {INDEX_NAME}")

# 2. Upload the three documents, each with its vector, and wait until all three can be searched.
search_client = SearchClient(os.environ["SEARCH_ENDPOINT"], INDEX_NAME, search_key)
results = search_client.upload_documents(
    documents=[{**doc, "content_vector": vector} for doc, vector in zip(DOCS, vectors)]
)
if not all(r.succeeded for r in results):
    sys.exit("Some documents didn't upload. Check the index in the Azure portal.")
for _ in range(15):
    if search_client.get_document_count() >= len(DOCS):
        break
    time.sleep(2)
print(f"Uploaded: {len(DOCS)} documents")

# 3. One hybrid search: a keyword search and a vector search in the same request, results merged.
hits = search_client.search(
    search_text=QUESTION,
    vector_queries=[VectorizedQuery(vector=embed([QUESTION])[0], k_nearest_neighbors=3, fields="content_vector")],
    select=["title", "url"],
    top=3,
)
print(f"Hybrid search: {QUESTION}")
for hit in hits:
    print(f"  {hit['@search.score']:.4f}  {hit['title']}  {hit['url']}")

# 4. Optional: an agent of its own (so your Part 3 agent stays as it is) with the index as a search tool.
AGENT_VARS = ("FOUNDRY_PROJECT_ENDPOINT", "FOUNDRY_MODEL_DEPLOYMENT", "SEARCH_CONNECTION_NAME")
if not all(os.environ.get(n) for n in AGENT_VARS):
    print("Skipping the agent step. To run it, also set: " + ", ".join(AGENT_VARS))
    sys.exit(0)

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import (
    AISearchIndexResource,
    AzureAISearchQueryType,
    AzureAISearchTool,
    AzureAISearchToolResource,
    PromptAgentDefinition,
)

INSTRUCTIONS = (
    "You answer questions about a made-up shop called Test Bakery, using only the search tool. "
    "Always cite the documents you used. If the documents don't have the answer, say I don't know."
)

project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
connection_id = project.connections.get(os.environ["SEARCH_CONNECTION_NAME"]).id

# Microsoft's own sample sets the query type to simple (keyword). The vector query types send the agent's
#   question as text, which needs a vectorizer on the index; this small script doesn't add one.
agent = project.agents.create_version(
    agent_name="test-bakery-docs-agent",
    definition=PromptAgentDefinition(
        model=os.environ["FOUNDRY_MODEL_DEPLOYMENT"],
        instructions=INSTRUCTIONS,
        tools=[
            AzureAISearchTool(
                azure_ai_search=AzureAISearchToolResource(
                    indexes=[
                        AISearchIndexResource(
                            project_connection_id=connection_id,
                            index_name=INDEX_NAME,
                            query_type=AzureAISearchQueryType.SIMPLE,
                        )
                    ]
                )
            )
        ],
    ),
)
print(f"Agent: {agent.name}, version {agent.version}")

openai = project.get_openai_client(agent_name=agent.name)
response = openai.responses.create(input=QUESTION, tool_choice="required")
print(response.output_text)

# Print each citation's link, so you can check the answer came from the right document.
for item in response.output:
    if getattr(item, "type", "") == "message":
        for part in item.content:
            for note in getattr(part, "annotations", None) or []:
                if getattr(note, "type", "") == "url_citation":
                    print(f"Source: {note.url}")
```
