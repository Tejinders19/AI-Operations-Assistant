# Project 3 Submission Checklist

This checklist maps the contents of this folder to the common submission requirements and Project 3 requirements in the IIT Patna final evaluation document.

## Common submission requirements

| Requirement in evaluation document | Included item |
|---|---|
| Complete Python source code | `app.py`, `agent.py`, `graph.py`, `state.py`, `tools/`, `utils/` |
| Proper and modular project structure | Project folders and modules |
| README with problem, solution, architecture and setup | `README.md` |
| Sample input data | `data/` |
| Sample output | `sample_outputs/example_tool_outputs.json` |
| Requirements file | `requirements.txt` |
| Configuration / example environment file | `.env.example` |
| Architecture diagram | `docs/architecture.md` |
| Demonstration | `docs/demo_script.md` supports a live demonstration during evaluation |
| GitHub repository contents | Folder is ready to be committed to a GitHub repository |

## Project 3 functional requirements

| Project 3 requirement | Implementation |
|---|---|
| At least three tools | Knowledge Search, Ticket Lookup, Ticket Creation |
| Understand user request | OpenAI chat model with tool calling |
| Decide and select tool | Tool descriptions and agent system instructions |
| Pass parameters to tools | LangChain `@tool` definitions |
| Process tool response | ToolNode returns results to the agent |
| Generate final response | Agent node produces the final answer |
| LangGraph state | `state.py` |
| LangGraph nodes | `agent` and `tools` nodes in `graph.py` |
| LangGraph edges | Entry and tool-to-agent edges in `graph.py` |
| Conditional routing | `route_after_agent` in `graph.py` |
| Multi-step workflow | Agent → Tool → Agent loop |
| Conversation state | `MemorySaver` with Streamlit `thread_id` |
| Validate required ticket fields | `tools/ticket_creation.py` |
| Avoid duplicate tickets | Active-ticket duplicate check |
| Handle missing information | Agent instructions and tool validation |
| Handle tool failures | Tool error results and Streamlit exception handling |
| Streamlit chat interface | `app.py` |
| Conversation history and reset | Streamlit chat history and Clear conversation button |
| Show tool activity | Tools used expander in the chat interface |

## Before submission

- [ ] Create `.env` from `.env.example` and add your own API key locally.
- [ ] Run the application and complete the live demonstration.
- [ ] Run `python -m unittest tests.test_tools -v`.
- [ ] Confirm `.env` is not included in the Git repository.
- [ ] Create a GitHub repository and push this project folder.
- [ ] Be ready to explain the agent node, tool node, state, conditional routing and each tool.

## Important notes

- `.env` is intentionally not included because it must contain a private API key.
- A GitHub repository cannot be created or populated without access to the user's GitHub account. This folder is prepared for the user to initialize and push.
- `docs/demo_script.md` is a script for a live demonstration. If the evaluator specifically requires a recorded video rather than a live demonstration, record one using this script.
- The included automated tests validate local tool functions. They do not replace a live test of OpenAI API calls and the Streamlit user interface.
