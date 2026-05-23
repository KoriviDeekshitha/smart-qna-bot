import streamlit as st
from groq import Groq

st.set_page_config(page_title="Smart Q&A Bot", page_icon="🤖")
st.title("🤖 Smart Q&A Bot")
st.caption("Powered by Groq AI - Free & Fast!")

api_key = st.sidebar.text_input("Enter your Groq API Key", type="password")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Ask me anything...")

if user_input:
    if not api_key:
        st.warning("⚠️ Please enter your Groq API key in the sidebar!")
    else:
        with st.chat_message("user"):
            st.write(user_input)

        st.session_state.messages.append({"role": "user", "content": user_input})

        client = Groq(api_key=api_key)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {"role": "system", "content": "You are a helpful friendly assistant. Answer clearly and concisely."},
                        *st.session_state.messages
                    ]
                )
                answer = response.choices[0].message.content
                st.write(answer)

        st.session_state.messages.append({"role": "assistant", "content": answer})