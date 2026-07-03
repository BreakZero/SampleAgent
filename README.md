# ReAct Travel Assistant

A small Python learning project that demonstrates a ReAct-style AI agent. The
agent uses an OpenAI model to decide which tool to call, retrieves current
weather data, searches for a suitable attraction with Tavily, and returns a
final travel recommendation.

## How it works

The agent repeatedly follows this cycle:

1. Send the user request and previous observations to the language model.
2. Parse one `Thought` and `Action` pair from the response.
3. Execute either `get_weather` or `get_attraction`.
4. Add the tool result as an `Observation`.
5. Continue until the model returns `Finish[...]` or the five-iteration limit
   is reached.

The tools used by the example are:

- [wttr.in](https://wttr.in/) for current weather data.
- [Tavily](https://www.tavily.com/) for attraction search.
- The OpenAI Responses API for agent reasoning and tool selection.

## Requirements

- Python 3.9 or later
- An OpenAI API key with access to the model configured in `main.py`
- A Tavily API key
- Internet access to OpenAI, Tavily, and wttr.in

## Installation

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activate it with:

```powershell
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
python -m pip install openai requests tavily-python
```

## Configuration

Copy the provided environment template:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Replace the placeholders in `.env` with your credentials:

```dotenv
OPENAI_API_KEY=your_openai_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

`main.py` automatically loads `.env` from the project directory. Existing
process environment variables take precedence over values from the file.

### Security

- Never commit `.env` or real API keys.
- `.gitignore` excludes environment files, credentials, private keys, and
  common local artifacts.
- Keep only non-sensitive placeholders in `.env.example`.
- If a key is accidentally exposed, revoke it at the provider immediately and
  create a replacement.

## Usage

Run the travel assistant:

```bash
python main.py
```

When using the included virtual environment without activating it:

```bash
.venv/bin/python main.py
```

The sample request is currently defined in `main.py`:

```python
user_prompt = "你好，请帮我查询一下今天北京的天气，然后根据天气推荐一个合适的旅游景点。"
```

Change `user_prompt` to test another city or travel request.

## Project structure

```text
.
├── .env.example              # Safe environment-variable template
├── .gitignore                # Local and sensitive file exclusions
├── client.py                 # OpenAI Responses API client
├── main.py                   # Agent loop and application entry point
├── network.py                # Standalone HTTP request example
├── system_prompt.py          # Agent instructions and action format
└── tools
    ├── get_attraction.py     # Tavily attraction search tool
    └── get_weather.py        # wttr.in weather tool
```

## Troubleshooting

### `Connection error`

Confirm that the machine can reach the external APIs and that no proxy,
firewall, or restricted execution environment is blocking outbound HTTPS.

### Authentication or permission error

Verify the corresponding key in `.env`. Also confirm that the OpenAI account
can access the model specified by `MODEL_ID` in `main.py`.

### `未配置TAVILY_API_KEY环境变量`

Add `TAVILY_API_KEY` to `.env`, ensure it is not empty, and restart the
program.

### The model response cannot be parsed

The application expects exactly one `Thought: ...` and `Action: ...` pair.
Review `AGENT_SYSTEM_PROMPT` in `system_prompt.py` and use a model that reliably
follows structured instructions.

## Reference

This learning example follows the agent-building and hands-on learning concepts
covered by Datawhale's **Hello-Agents: Building an AI Agent from Scratch**:

- Online tutorial: <https://datawhalechina.github.io/hello-agents/>
- Source repository: <https://github.com/datawhalechina/hello-agents>

