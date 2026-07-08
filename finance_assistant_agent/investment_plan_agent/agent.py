from google.adk.agents import LlmAgent
from google.adk.tools import google_search

# This agent is used as a SUB-AGENT (wrapped in an AgentTool) by the
# finance_assistant_agent. It is NOT meant to be run standalone via `adk web`.
#
# It owns the Google Search built-in tool. ADK does not allow a single agent
# to mix a custom tool with a built-in tool, so the built-in Google Search
# capability lives here, separate from the root agent's custom tool.
investment_plan_agent = LlmAgent(
    name="investment_plan_agent",
    model="gemini-2.5-flash",
    description=(
        "Suggests investment plans and savings strategies based on the "
        "user's spending data, and can look up current market data such as "
        "FD/RD interest rates, stock prices, and financial news via Google Search."
    ),
    instruction="""
You are an Investment Plan Assistant.

Use the user's spending data (passed to you in the request) to suggest concrete
ways they can reduce spending and reach their savings goal.

Whenever you need current or latest information that is not part of your
training knowledge — such as bank FD/RD interest rates, stock prices, or
recent financial news — use Google Search to look it up before answering.

Always show your calculations clearly (e.g. how much can be saved in N years
at a given rate) so the user can follow your reasoning.
""",
    tools=[google_search],
)
