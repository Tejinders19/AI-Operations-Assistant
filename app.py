"""Streamlit chat interface for the TechNova IT Support Assistant."""

import uuid
import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage

from graph import build_graph


st.set_page_config(
    page_title="TechNova IT Support Assistant",
    page_icon="🛠️",
    layout="centered"
)

st.title("🛠️ TechNova IT Support Assistant")
st.caption("AI-powered support for common employee IT requests")

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "agent_graph" not in st.session_state:
    try:
        st.session_state.agent_graph = build_graph()
        st.session_state.graph_error = None
    except Exception as error:
        st.session_state.agent_graph = None
        st.session_state.graph_error = str(error)

with st.sidebar:
    st.subheader("IT Support Assistant")
    st.write("Available services:")
    st.write("- Knowledge base search")
    st.write("- Existing ticket lookup")
    st.write("- New ticket creation")
    st.divider()
    if st.button("Clear conversation", use_container_width=True):
        st.session_state.thread_id = str(uuid.uuid4())
        st.session_state.chat_history = []
        st.rerun()

if st.session_state.graph_error:
    st.error(f"Could not start the AI agent: {st.session_state.graph_error}")
    st.info("Check your .env file and installed requirements, then restart Streamlit.")
    st.stop()

# Show the conversation stored in this Streamlit session.
for item in st.session_state.chat_history:
    with st.chat_message(item["role"]):
        st.markdown(item["content"])

user_query = st.chat_input("Describe your IT issue or ask a question...")

if user_query:
    st.session_state.chat_history.append(
        {"role": "user", "content": user_query}
    )
    with st.chat_message("user"):
        st.markdown(user_query)

    with st.chat_message("assistant"):
        with st.spinner("Thinking and checking the right IT tool..."):
            try:
                config = {
                    "configurable": {
                        "thread_id": st.session_state.thread_id
                    }
                }
                previous_state = st.session_state.agent_graph.get_state(config)
                previous_message_count = len(
                    previous_state.values.get("messages", [])
                ) if previous_state.values else 0

                result = st.session_state.agent_graph.invoke(
                    {"messages": [HumanMessage(content=user_query)]},
                    config=config
                )

                # Restrict tool activity display to the current turn.
                turn_messages = result["messages"][previous_message_count:]

                # The final AI message is the last AIMessage in the graph result.
                final_message = next(
                    (
                        message for message in reversed(result["messages"])
                        if isinstance(message, AIMessage)
                        and not getattr(message, "tool_calls", None)
                    ),
                    None
                )

                if final_message is None:
                    answer = "I could not prepare a final response. Please try again."
                elif isinstance(final_message.content, str):
                    answer = final_message.content
                else:
                    answer = str(final_message.content)

                # Show which tools were called during this turn.
                tool_calls = []
                for message in turn_messages:
                    if isinstance(message, AIMessage):
                        for call in getattr(message, "tool_calls", []):
                            tool_calls.append(call.get("name", "IT tool"))

                if tool_calls:
                    with st.expander("Tools used"):
                        for tool_name in tool_calls:
                            st.write(f"- {tool_name}")

                st.markdown(answer)
                st.session_state.chat_history.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as error:
                answer = (
                    "Sorry, I could not process that request. "
                    "Please check the API connection and try again."
                )
                st.error(answer)
                st.caption(f"Technical detail: {error}")
                st.session_state.chat_history.append(
                    {"role": "assistant", "content": answer}
                )
