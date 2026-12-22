
import streamlit as st

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_vericto import VerictoSQLDatabase, VerictoSQLCheck
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langgraph.checkpoint.memory import InMemorySaver

from config import GROQ_API_KEY, SYSTEM_PROMPT


# Page Configuration

st.set_page_config(
    page_title="SQL AI Assistant",
    page_icon="🗄️",
    layout="centered"
)

st.title("🗄️ SQL AI Assistant")
st.caption("Ask questions about your database using natural language.")


# Initialize Agent

@st.cache_resource
def initialize_agent():

    db = VerictoSQLDatabase.from_uri(
        "sqlite:///database.db",
        offline=True
    )

    model = ChatGroq(
        model="openai/gpt-oss-20b",
        api_key=GROQ_API_KEY
    )

    toolkit = SQLDatabaseToolkit(
        db=db,
        llm=model
    )

    tools = [
        *toolkit.get_tools(),
        VerictoSQLCheck.from_database(db)
    ]

    memory = InMemorySaver()

    agent = create_agent(
        name="SQL_AGENT",
        model=model,
        tools=tools,
        system_prompt=SYSTEM_PROMPT,
        checkpointer=memory
    )

    return agent


agent = initialize_agent()


# Session State

if "messages" not in st.session_state:
    st.session_state.messages = []

if "thread_id" not in st.session_state:
    st.session_state.thread_id = "123"


# Display Chat History

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat Input

if query := st.chat_input("Ask something about your database..."):

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    with st.chat_message("user"):
        st.markdown(query)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Analyzing your database..."):

            try:
                response = agent.invoke(
                    {
                        "messages": [
                            {
                                "role": "user",
                                "content": query
                            }
                        ]
                    },
                    {
                        "configurable": {
                            "thread_id": st.session_state.thread_id
                        }
                    }
                )

                result = response["messages"][-1].content

                st.markdown(result)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result
                })

            except Exception as e:

                error_message = f"Error: {str(e)}"

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })


# Sidebar

with st.sidebar:

    st.header("Settings")

    st.write("**Model:** GPT-OSS-20B")

    st.write("**Database:** SQLite")

    st.write("**Agent:** SQL_AGENT")

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []
        st.session_state.thread_id = str(
            __import__("uuid").uuid4()
        )

        st.rerun()
