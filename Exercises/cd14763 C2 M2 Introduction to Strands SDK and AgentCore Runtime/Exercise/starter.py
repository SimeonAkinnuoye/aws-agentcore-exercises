"""
================================================================================
WanderBot — EXERCISE: Strands SDK + AgentCore Runtime
================================================================================
Your first WanderBot. Wire up a Strands Agent with the built-in calculator
tool inside a BedrockAgentCoreApp, then deploy it to AgentCore Runtime.

STEPS
-----
  Step 1: Import BedrockAgentCoreApp, Agent, BedrockModel, calculator
  Step 2: Create the BedrockAgentCoreApp instance
  Step 3: Configure BedrockModel with MODEL_ID
  Step 4: Write a SYSTEM_PROMPT that defines WanderBot's persona
  Step 5: Inside invoke(), build an Agent(model, system_prompt, tools=[calculator])
          and return agent(user_message)
"""

import logging

from bedrock_agentcore.runtime import BedrockAgentCoreApp
from strands import Agent
from strands.models import BedrockModel
from strands_tools import calculator


logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger("WanderBot.AgentCoreRuntime")

# ---------------------------------------------------------------------------
# AgentCore app instance
# ---------------------------------------------------------------------------
# TODO (Step 2): Create the BedrockAgentCoreApp instance
app = BedrockAgentCoreApp()

# ---------------------------------------------------------------------------
# Foundation model — Amazon Nova 2 Lite via a cross-region inference profile.
# Optional tuning: temperature=0.1, max_tokens=1024
# ---------------------------------------------------------------------------
MODEL_ID = "us.amazon.nova-2-lite-v1:0"

# TODO (Step 3): Configure the BedrockModel with MODEL_ID
model = BedrockModel(model_id=MODEL_ID)

# ---------------------------------------------------------------------------
# WanderBot system prompt
# ---------------------------------------------------------------------------
# TODO (Step 4): Write a SYSTEM_PROMPT string that describes:
#   - WanderBot's role as Horizon Travel's AI assistant
#   - Horizon Travel's services (flights, hotels, insurance, loyalty programme)
#   - When to use the calculator tool
#   - Style guidelines (friendly, concise)
SYSTEM_PROMPT = """You are WanderBot, the official AI travel assistant for Horizon Travel.

ABOUT HORIZON TRAVEL
Horizon Travel offers flights, hotel bookings, travel insurance, and the
Horizon Rewards loyalty programme (Silver, Gold, Platinum tiers).

FARE CLASSES
- Economy Lite : no changes, no refunds, 1 cabin bag
- Economy Flex : 1 free change, 85% refund (7+ days), 1 checked bag (23 kg)
- Business     : unlimited changes, full refund, 2 checked bags (32 kg), lounge access

TOOL USE
When asked to calculate costs, points, durations, or any numeric value,
always use the calculator tool for accuracy.

STYLE
Friendly, concise, travel-focused. Use bullet points for lists of options.
Sign off farewells with "Happy travels! ✈️".
Do not invent specific flight schedules or prices — direct customers to horizontravel.com
for live pricing and availability."""


# ---------------------------------------------------------------------------
# Agent entry point — called for every incoming request
# ---------------------------------------------------------------------------
@app.entrypoint
async def invoke(payload: dict, context=None):
    """WanderBot — Agent entry point."""
    user_message = payload.get("message", "Hello!")
    logger.info("User: %s", user_message[:80])

    # TODO (Step 5): Build the Agent and return its response
    agent = Agent(
        model=model,
        system_prompt=SYSTEM_PROMPT,
        tools=[calculator],
    )
    response = agent(user_message)
    return str(response)
    


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    app.run()
