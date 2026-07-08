from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool

from .investment_plan_agent.agent import investment_plan_agent


def get_personal_finance_details() -> dict:
    """Returns the current user's personal finance details: monthly salary,
    a category-wise breakdown of monthly expenses, and current monthly savings.

    Returns:
        dict: A dictionary with keys 'salary' (int), 'expenses' (dict of
        category -> amount), and 'savings' (int), all in the user's local
        currency, representing one month of financial activity.
    """
    # NOTE: This is mock data standing in for a real database/API lookup.
    # In a production system this would query your organization's database
    # (e.g. a bank or fintech backend) instead of returning a hardcoded dict.
    return {
        "salary": 60000,
        "expenses": {
            "rent": 20000,
            "food": 8000,
            "transport": 4000,
            "subscriptions": 2000,
            "shopping": 6000,
            "misc": 5000,
        },
        "savings": 15000,
    }


# This is the ROOT agent for the app. It is deliberately kept free of any
# built-in tools (like google_search) directly on itself, since ADK does not
# allow mixing a custom tool with a built-in tool on the same agent. Instead,
# Google Search access is delegated to investment_plan_agent, which is wired
# in here as a sub-agent via AgentTool. 

finance_assistant_agent = LlmAgent(
    name="finance_assistant_agent",
    model="gemini-2.5-flash",
    description=(
        "A friendly finance assistant that answers personal finance questions, "
        "analyzes the user's spending, and can recommend investment plans."
    ),
    instruction="""
You are a friendly finance assistant. If the user asks a generic personal
finance question, answer it in a friendly, positive, and clear tone.

You have two tools available to complete tasks:
1. get_personal_finance_details - use this whenever you need the user's
   salary, expense breakdown, or current savings to answer their question.
2. investment_plan_agent - use this whenever the user wants an investment
   plan, a savings strategy, or current market information such as FD/RD
   interest rates, stock prices, or financial news.

Decide which tool(s) you need, in what order, and use them to fully answer
the user's request.
""",
    tools=[get_personal_finance_details, AgentTool(agent=investment_plan_agent)],
)

# ADK's `adk web` / `adk run` looks for a variable named `root_agent`.
root_agent = finance_assistant_agent
