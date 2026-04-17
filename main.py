import streamlit as st
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()

# Page config
st.set_page_config(page_title="Jobe AI Chatbot", page_icon="🤖", layout="centered")

# Model setup
model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
agent = create_agent(model=model, tools=[])

# Title
st.title("🤖 Jobe AI Chatbot")
st.caption("Your personal AI assistant")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input at bottom (modern UX)
user_input = st.chat_input("Type your message...")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # AI response with spinner
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = agent.invoke({
                "messages": [HumanMessage(content=user_input)]
            })
            answer = response["messages"][-1].content
            st.markdown(answer)

    # Save AI response
    st.session_state.messages.append({"role": "assistant", "content": answer})