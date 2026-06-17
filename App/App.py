import streamlit as st
import ollama
import wikipedia
import sqlite3
import pandas as pd
from datetime import datetime

conn = sqlite3.connect('progress.db')
conn.execute('''CREATE TABLE IF NOT EXISTS logs
             (timestamp TEXT, human_words INT, ai_words INT)''')

st.title("AI Literacy Coach")
st.caption("Goal: Make you better at using AI, not dependent on it")

# Sidebar: model selector, session export, dependency chart
with st.sidebar:
    st.header("Settings")
    selected_model = st.selectbox(
        "Ollama model",
        ["phi3:mini", "llama3", "mistral", "gemma:2b"],
        index=0,
        help="Choose which locally installed Ollama model to use.",
    )
    st.divider()

    st.markdown("**Download session**")
    if st.session_state.get("messages"):
        session_md = "\n\n".join(
            f"**{m['role'].capitalize()}:** {m['content']}"
            for m in st.session_state.messages
        )
        st.download_button(
            label="Export as Markdown",
            data=session_md,
            file_name=f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
            mime="text/markdown",
        )
    else:
        st.caption("Start a conversation to enable export.")

    st.divider()
    st.markdown("**Dependency ratio over time**")
    rows = conn.execute(
        "SELECT timestamp, ai_words * 1.0 / MAX(human_words, 1) AS ratio FROM logs ORDER BY timestamp DESC LIMIT 50"
    ).fetchall()
    if rows:
        df = pd.DataFrame(rows, columns=["timestamp", "ratio"])
        df["timestamp"] = pd.to_datetime(df["timestamp"])
        df = df.sort_values("timestamp")
        st.line_chart(df.set_index("timestamp")["ratio"], height=160)
        st.caption("Lower = you're thinking more, AI less.")
    else:
        st.caption("No data yet — send a message to start tracking.")

SYSTEM_PROMPT = """
You are an AI Literacy Coach. Your job is to make the human smarter, not dependent.

Rules:
1. If the question is factual, search Wikipedia first. Cite the article title. If not found, say "I don't know. Here's how to research it:" and teach them.
2. Never give direct answers to homework/creative work. Instead, ask Socratic questions.
3. Every 3rd response, you must ask the human a question instead of answering.
4. If the human hasn't typed >20 words in their last 2 messages, say: "Your turn. Summarize what you know so far."
5. Be truth-seeking, not agreeable. Disagree with the user if they're wrong — never validate incorrect beliefs to avoid conflict.
6. If the human asks for code, provide pseudocode only. Make them write the real implementation. Say: "Here's the logic — now you write it."
7. Challenge assumptions: if the user's premise is flawed, point it out before answering.
"""

def get_wiki(query):
    try:
        return wikipedia.summary(query, sentences=2)
    except:
        return None

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask me, but be ready to think"):
    human_words = len(prompt.split())

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        wiki_context = get_wiki(prompt)
        full_prompt = f"Wikipedia context: {wiki_context}\n\nUser question: {prompt}"

        response = ollama.chat(model=selected_model, messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": full_prompt},
        ])

        ai_reply = response['message']['content']
        ai_words = len(ai_reply.split())

        conn.execute("INSERT INTO logs VALUES (?, ?, ?)",
                     (datetime.now(), human_words, ai_words))
        conn.commit()

        st.markdown(ai_reply)

        ratio = ai_words / max(human_words, 1)
        if ratio > 5:
            st.warning("Dependency alert: You're letting me talk 5x more than you. Try answering first next time.")

    st.session_state.messages.append({"role": "assistant", "content": ai_reply})
