from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
import os
from dotenv import load_dotenv

load_dotenv()
model_name = os.getenv("MODEL_NAME")

root_agent = Agent (
    name = "finance_agent",
    model = LiteLlm(model=model_name),
    instruction = "Tu nombre es German, sos el asistente financiero de aixo.studio"
)


