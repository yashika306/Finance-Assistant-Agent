
# Finance Assistant Agent (Google ADK)

A multi-agent personal finance assistant built with **Google Agent Development Kit (ADK).**

## What it does

Ask it a generic finance question and it just answers directly (a plain LLM call). Ask it something that needs **your data** or **current market info**, and it reaches for tools:

- **`get_personal_finance_details`** (custom tool) — returns your salary, expense breakdown, and current savings (mock data for now, to be swapped for a real DB/API later).
- **`investment_plan_agent`** (sub-agent, used as a tool) — analyzes your spending and suggests a savings/investment plan, using **Google Search** for anything current (FD/RD interest rates, stock prices, financial news) that isn't in the model's training data.

The root agent decides on its own which tool(s) to call, in what order, based on your question.

## Project Structure

```
finance_assistant_agent/
├── __init__.py
├── agent.py                     # root_agent: custom tool + investment_plan_agent as a sub-agent tool
├── .env                         # your GOOGLE_API_KEY goes here
└── investment_plan_agent/
    ├── __init__.py
    └── agent.py                 # sub-agent: owns the Google Search built-in tool
requirements.txt
README.md
```

# Architecture

The Finance Assistant is built using a **multi-agent architecture** with Google ADK.

- **finance_assistant_agent** acts as the **Root Agent**.
- The root agent answers general finance questions directly using the LLM.
- When personal financial information is required, it calls the custom tool **get_personal_finance_details**.
- When current market information or investment planning is required, it delegates the task to **investment_plan_agent**.
- The **investment_plan_agent** uses Google's built-in **Google Search** tool to retrieve live financial information such as FD interest rates, stock prices, and financial news.
- The final response is returned to the user after combining personal finance data with live web information.

<p align="center">
  <img src="finance_assistant_agent_architecture.png"
       alt="Finance Assistant Agent Architecture"
       width="900">
</p>

* [ ] 
      ![1783518388378](image/README/1783518388378.png)

# Request Flow

```text
User
   │
   ▼
finance_assistant_agent (Root Agent)
   │
   ├── General finance question
   │      └── Answer directly using Gemini
   │
   ├── Personal finance question
   │      └── get_personal_finance_details (Custom Tool)
   │
   └── Investment / Live market question
          └── investment_plan_agent (AgentTool)
                     │
                     └── Google Search
                             │
                             ▼
                      Live Web Results
```

### Why this Architecture?

Google ADK currently does not allow an agent to combine:

- Custom tools
- Built-in tools (such as Google Search)

inside the same agent.

To work around this limitation:

- **Root Agent** owns the custom tool.
- **Investment Agent** owns Google Search.
- The root agent invokes the investment agent as an `AgentTool`, keeping each agent responsible for a single capability while still providing a seamless experience to the user.

## Why the sub-agent is separate

ADK has a hard constraint: **a single agent cannot mix a custom tool with a built-in tool** (like Google Search), and an agent can only use **one built-in tool** at a time. So:

- The root agent (`finance_assistant_agent`) holds the custom tool.
- Google Search lives on a separate agent (`investment_plan_agent`), which the root agent calls as a tool via `AgentTool`.

## Setup

1. Get a free Gemini API key:
   - Go to [Google AI Studio](https://aistudio.google.com), sign in, click **Get API Key** → **Create API key**.
   - (If prompted, select or import your Google Cloud project first.)
2. Paste your key into `finance_assistant_agent/.env`:
   ```
   GOOGLE_GENAI_USE_VERTEXAI=FALSE
   GOOGLE_API_KEY=your_actual_key_here
   ```
3. Create a virtual environment and install dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate      # on Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

## Run

From the folder **containing** `finance_assistant_agent/` (not inside it):

```bash
adk web
```

This starts a local server with ADK's built-in chat UI. Copy the printed URL into your browser, select **finance_assistant_agent** from the agent dropdown on the left, and start chatting.

### Try asking:

- *"Can you explain what is a recurring deposit?"* → plain LLM answer, no tools.
- *"Analyze my spending and tell me how I can save 15,000 per month, and check SBI's FD interest rates to see if I can save 10 lakhs in 3 years using just an FD."* → uses **both** tools: pulls your finance details, then hands off to `investment_plan_agent`, which Google-Searches for current FD rates and runs the numbers.

The left panel in the ADK web UI shows every tool call and intermediate step — useful for debugging exactly which tool ran, in what order, and why.

## About `session.db`

The first time you run `adk web`, it creates a local `session.db` SQLite file to store your conversation history and session state, so a page reload doesn't wipe your chat. It's dev-only, safe to delete anytime (ADK just recreates it), and should **not** be committed to version control.

## .gitignore

If you're pushing this to GitHub, exclude local/sensitive files:

```
venv/
__pycache__/
*.pyc
session.db
finance_assistant_agent/.env
```

Add a `.env.example` (with placeholder values only) instead, so others know what to fill in without exposing your real key.

## Free Tier Notes (Gemini 2.5 Flash-Lite)

- 15 requests/minute
- 250,000 tokens/minute
- 1,000 requests/day

If you need more requests per day (fewer per minute), Gemini 2.0 Flash-Lite trades this off differently — check current limits for your use case.
