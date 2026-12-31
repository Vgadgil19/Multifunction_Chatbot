from dotenv import load_dotenv, find_dotenv
import os

load_dotenv(find_dotenv(), override=True)

print("Agent ID:", os.getenv("LANGSMITH_AGENT_ID"))
print("Agent Environment:", os.getenv("LANGSMITH_AGENT_ENVIRONMENT"))
print("Tracing:", os.getenv("LANGSMITH_TRACING"))
print("Project:", os.getenv("LANGCHAIN_PROJECT"))