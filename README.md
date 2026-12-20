# AI Operations Assistant Using Agentic AI

**GenAI Development Program – Final Evaluation (Project 3)**

A simple AI-powered IT support assistant for a fictional organization, TechNova Solutions. Employees can ask IT questions, look up existing support tickets, and request new tickets through a Streamlit chat interface.

## 1. Problem statement

Employees often need help with common IT issues such as VPN access, email problems, laptop issues and support-ticket status. This project demonstrates how an AI assistant can understand an employee's request, select an appropriate tool, execute that tool and return a clear response.

## 2. Solution overview

The application uses an OpenAI chat model to understand the employee's request and select one of three Python tools. LangGraph orchestrates the agent and tool execution workflow. Local JSON files act as the sample data store, so no enterprise system integration is required.

### Available operations

| Tool | What it does |
|---|---|
| Knowledge Search | Searches the local IT knowledge base for relevant help articles. |
| Ticket Lookup | Finds tickets by employee ID or ticket ID. |
| Ticket Creation | Validates the request and creates a ticket in the local JSON file. |

## 3. Architecture

See [`docs/architecture.md`](docs/architecture.md) for the Mermaid architecture diagram.

High-level flow:

`Employee → Streamlit → OpenAI Agent → LangGraph Routing → Tool → Local JSON → Agent Response`

## 4. Technology stack

- Python
- OpenAI API through LangChain OpenAI integration
- LangGraph for workflow orchestration
- Streamlit for the chat interface
- JSON files for local sample data
- Python `unittest` for basic automated tests

## 5. Project structure

```text
AI_Operations_Assistant/
├── app.py
├── agent.py
├── graph.py
├── state.py
├── tools/
│   ├── __init__.py
│   ├── knowledge_search.py
│   ├── ticket_lookup.py
│   └── ticket_creation.py
├── utils/
│   ├── __init__.py
│   └── data_utils.py
├── data/
│   ├── employees.json
│   ├── tickets.json
│   ├── knowledge_base.json
│   └── sample_inputs.json
├── tests/
│   └── test_tools.py
├── sample_outputs/
│   └── example_tool_outputs.json
├── docs/
│   └── architecture.md
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 6. Setup instructions

### Prerequisites
- Python 3.10 or later
- An OpenAI API key with access to the selected model
- Internet access for OpenAI API requests

### Create and activate a virtual environment

Windows:
```bash
python -m venv venv
venv\\Scripts\\activate
```

macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure the API key

Copy `.env.example` to `.env` and add your own API key:

```text
OPENAI_API_KEY=your_actual_openai_api_key
OPENAI_MODEL=gpt-4o-mini
```

Never commit `.env` or share your API key. The `.gitignore` file excludes `.env`.

## 7. Run the application

From the project root:

```bash
streamlit run app.py
```

Streamlit will display a local URL in the terminal. Open that URL in your browser.

## 8. Sample inputs

The sample prompts are also available in `data/sample_inputs.json`.

### Knowledge search
> How can I reset my VPN password?

Expected behaviour: the agent selects the knowledge search tool and returns the relevant VPN password article.

### Ticket lookup
> Can you check my existing laptop issue? My employee ID is EMP1001.

Expected behaviour: the agent selects ticket lookup and returns the matching ticket, if available.

### Ticket creation
> My office printer is not working. Please raise a ticket.

Expected behaviour: the agent asks for missing required details such as employee ID, category or issue description. After collecting the required information, it can call the ticket creation tool.

### Duplicate ticket
Ask to create an active ticket with the same employee ID, category and description as an existing active ticket.

Expected behaviour: the tool reports the existing ticket ID rather than creating a duplicate.

## 9. Run automated tests

The local tool tests do not require an OpenAI API key:

```bash
python -m unittest tests.test_tools -v
```

The test suite checks:
- Knowledge search result and blank query handling
- Ticket lookup and unknown employee handling
- Ticket creation required-field validation
- Unknown employee rejection
- Duplicate active ticket detection
- Successful ticket creation and ticket ID generation

The current automated test run completed with **8 tests passing**. These tests cover local Python tool behaviour; they do not verify live OpenAI API calls or the full Streamlit chat experience.

## 10. State and memory

LangGraph uses `MemorySaver` with a `thread_id` to retain messages for the active conversation during the running application session. The Streamlit app reuses the same thread ID until the user clears the conversation.

This is in-memory conversation state. It is not permanent storage and is cleared when the application process is restarted.

## 11. Validation and safety

- Ticket creation checks that employee ID, category and description are provided.
- Employee IDs are checked against the local employee data.
- A matching active ticket is checked before creating a new one.
- The agent is instructed not to invent ticket IDs, statuses or employee details.
- The agent should only confirm ticket creation when the tool reports success.
- Tool failures are returned as errors rather than being treated as successful operations.

## 12. Key design decisions

1. **Local JSON data:** keeps the project easy to run and avoids requiring a database server.
2. **Separate Python tools:** each operation can be understood and tested independently.
3. **OpenAI tool calling:** lets the model interpret natural-language requests and choose a tool.
4. **LangGraph:** makes the agent, tool execution and conditional routing explicit.
5. **Streamlit:** provides a lightweight interface suitable for a local demonstration.

## 13. Limitations

- The employee, ticket and knowledge-base records are fictional sample data.
- The knowledge search currently uses basic keyword matching, not semantic search.
- Ticket creation updates a local JSON file and is not connected to a real IT service-management platform.
- The duplicate check is a basic exact-match check for active tickets; it is not a full similarity or concurrency-safe duplicate detection system.
- Conversation memory is temporary and is not persisted across application restarts.
- OpenAI API usage requires a valid API key and may incur charges.

## 14. Demonstration checklist

1. Start the Streamlit app.
2. Ask a VPN how-to question and show the knowledge search tool.
3. Ask for the status of a sample employee's ticket.
4. Request a new ticket and provide any missing details.
5. Show the generated ticket ID and the updated `data/tickets.json`.
6. Try an invalid employee ID or duplicate request and show the validation response.
7. Clear the conversation and demonstrate that the chat starts fresh.

## 15. Submission contents

The project includes Python source code, local sample data, automated tests, a requirements file, environment example, architecture diagram and this README.

Before publishing to GitHub, confirm `.env` is not tracked and do not commit any real API key.


## Submission checklist
See [`SUBMISSION_CHECKLIST.md`](SUBMISSION_CHECKLIST.md) for a direct mapping of the project files to the evaluation document requirements. See [`docs/github_setup.md`](docs/github_setup.md) for steps to publish the project to GitHub.
