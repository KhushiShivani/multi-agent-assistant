import streamlit as st
from main import coordinator_agent

st.set_page_config(page_title="DataMind Productivity Assistant", page_icon="🤖")

st.title("DataMind Productivity Assistant")
st.subheader("Your Multi-Agent AI Productivity Tool")

st.markdown("**Powered by:** Coordinator Agent → Task Agent | Calendar Agent | Notes Agent")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask me anything... add task, schedule meeting, save notes"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Agents working..."):
            agent_used, response = coordinator_agent(prompt)
            full_response = f"**[{agent_used}]**\n\n{response}"
            st.markdown(full_response)
    st.session_state.messages.append({"role": "assistant", "content": full_response})