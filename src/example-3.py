# Foundry SDK, Project Endpoint, Entra Login
# Requires az login
import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

load_dotenv()

project_client = AIProjectClient(
    credential=DefaultAzureCredential(),
    endpoint=os.getenv("AZURE_PROJECT_ENDPOINT") or "localhost"
)

openai_client = project_client.get_openai_client()
response = openai_client.responses.create(
    model=os.getenv("AZURE_OPENAI_MODEL") or "gpt-4.1-mini",
    input="Explain machine learning in simple terms."
)

print(f"Response: {response.output_text}")
print(f"Response ID: {response.id}")
if "usage" in response:
    print(f"Tokens used: {response.usage.total_tokens}")
print(f"Status: {response.status}")