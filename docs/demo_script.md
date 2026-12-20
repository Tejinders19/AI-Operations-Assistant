# Live Demonstration Script (5–7 minutes)

## 1. Introduction
"I built an AI Operations Assistant for a fictional company called TechNova Solutions. It helps employees with common IT support requests. The application uses OpenAI for request understanding, LangGraph for workflow orchestration, Python tools for actions, JSON for local sample data and Streamlit for the interface."

## 2. Explain the architecture
"When an employee sends a message, the OpenAI model decides whether a tool is required. LangGraph checks whether the model returned a tool call. If yes, it routes the request to the tool node. The tool runs and returns its result to the agent. The agent then prepares the final response."

## 3. Demonstrate knowledge search
Ask: "How can I reset my VPN password?"
Explain that the agent selects the knowledge search tool, which searches the local knowledge base and returns the matching article.

## 4. Demonstrate ticket lookup
Ask: "Can you check my existing laptop issue? My employee ID is EMP1001?"
Explain that the ticket lookup tool checks the local ticket data and returns matching ticket information.

## 5. Demonstrate ticket creation
Ask: "My office printer is not working. Please raise a ticket."
Provide the employee ID and issue details if the agent asks.
Explain that the tool validates the fields, checks for a matching active ticket, generates a ticket ID and saves the record in `data/tickets.json`.

## 6. Demonstrate validation
Try an unknown employee ID or submit the same active ticket details again.
Explain that the tool rejects an unknown employee and avoids creating a matching active duplicate.

## 7. Close
"This project demonstrates tool calling, agent decision-making, LangGraph state, conditional routing, local data integration and a simple chat interface. It is a local demonstration and does not connect to a real enterprise ticketing system."
