# Architecture – AI Operations Assistant

```mermaid
flowchart TD
    A[Employee request in Streamlit] --> B[LangGraph Agent Node]
    B --> C[OpenAI Chat Model]
    C --> D{Tool call returned?}
    D -- No --> H[Final response in Streamlit]
    D -- Yes --> E[LangGraph Tool Node]
    E --> F{Selected tool}
    F --> G1[Knowledge Search]
    F --> G2[Ticket Lookup]
    F --> G3[Ticket Creation]
    G1 --> I[Local JSON data]
    G2 --> I
    G3 --> I
    I --> J[Tool result]
    J --> B
```

## Main components
- **Streamlit (`app.py`)**: accepts employee messages and displays responses.
- **OpenAI (`agent.py`)**: interprets the request and chooses an available tool.
- **LangGraph (`graph.py`)**: manages the agent node, conditional routing and tool execution.
- **State (`state.py`)**: stores messages for the active conversation thread.
- **Tools (`tools/`)**: implement knowledge search, ticket lookup and ticket creation.
- **Local JSON (`data/`)**: stores sample employees, tickets and knowledge articles.

## Request lifecycle
1. The employee submits a request in Streamlit.
2. The agent receives the current conversation messages.
3. The OpenAI model decides whether a tool is required and, if so, selects a tool with arguments.
4. LangGraph routes tool calls to its tool execution node.
5. The tool reads or updates the local JSON data and returns a result.
6. The result is sent back to the agent.
7. The agent prepares a final response for the employee.
8. If the model does not request a tool, the workflow ends with its response.
