import streamlit as st, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import apply_styles, api_key_input, groq_chat

st.set_page_config(page_title="Lesson 3 – Short-Term Memory", page_icon="💬", layout="wide")
apply_styles()

st.markdown("""
<style>
.chat-user { background:#e0e7ff; border-radius:10px; padding:0.6rem 1rem; margin-bottom:0.5rem; text-align:right; color:#1e1b4b; }
.chat-ai   { background:#f1f5f9; border-radius:10px; padding:0.6rem 1rem; margin-bottom:0.5rem; color:#1e293b; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="page-header">💬 Lesson 3 – Short-Term Memory</div>', unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["📖 Concept", "💻 Live Chat Demo", "✏️ Exercise"])

with tab1:
    st.markdown("### The context window is memory")
    st.markdown("""
LLMs are **stateless** — each API call starts fresh. To maintain a conversation you
must pass the *entire* history with every request.

```
Request N:
┌──────────────────────────────────────────────┐
│ system: "You are a helpful AI tutor."        │
│ user:   "Hi, my name is Priya."              │
│ assistant: "Hello Priya! How can I help?"    │
│ user:   "What's my name?"  ← new turn       │
└──────────────────────────────────────────────┘
```

The model "remembers" Priya's name only because you included the earlier turns.
    """)

    st.markdown("### Context window strategies")
    st.dataframe({
        "Strategy":    ["Sliding window", "Summarisation", "RAG", "Truncation"],
        "How":         ["Keep last N messages", "Compress older turns", "Retrieve relevant chunks", "Drop oldest messages"],
        "Trade-off":   ["Loses early context", "Loses detail", "Adds latency", "Simple but lossy"],
    }, use_container_width=True, hide_index=True)

    st.markdown('<div class="concept-box">💡 For most chatbots, a <b>sliding window of 20–40 turns</b> is a good default. Add summarisation once conversations regularly exceed that.</div>', unsafe_allow_html=True)

with tab2:
    st.markdown("### Live multi-turn chat")
    st.markdown("Full history is stored in `st.session_state` and resent each turn — exactly as you would in production.")

    api_key = api_key_input("l3")
    system_prompt = st.text_input("System prompt", value="You are a friendly AI tutor for an AI engineering course.")

    if "l3_msgs" not in st.session_state:
        st.session_state.l3_msgs = []

    for msg in st.session_state.l3_msgs:
        css = "chat-user" if msg["role"] == "user" else "chat-ai"
        icon = "🧑‍💻" if msg["role"] == "user" else "🤖"
        st.markdown(f'<div class="{css}">{icon} {msg["content"]}</div>', unsafe_allow_html=True)

    user_input = st.chat_input("Ask anything…")
    if user_input:
        st.session_state.l3_msgs.append({"role": "user", "content": user_input})
        if api_key:
            try:
                with st.spinner("Thinking… ⚡"):
                    reply = groq_chat(api_key, st.session_state.l3_msgs, system=system_prompt)
            except Exception as e:
                reply = f"[Error: {e}]"
        else:
            reply = "(No API key — simulated reply)"
        st.session_state.l3_msgs.append({"role": "assistant", "content": reply})
        st.rerun()

    col1, col2 = st.columns(2)
    with col1:
        st.caption(f"🗂 Messages in history: {len(st.session_state.l3_msgs)}")
    with col2:
        if st.button("🗑 Clear history"):
            st.session_state.l3_msgs = []
            st.rerun()

    with st.expander("🔍 Raw history JSON"):
        st.json(st.session_state.l3_msgs)

with tab3:
    st.markdown("### Mini-exercise")
    st.markdown("""
You have a 10 000-token conversation history. Your model has an 8 192-token context window
and your system prompt takes 500 tokens. You want to keep the most recent **4 turns**.

Write a Python one-liner that trims `messages` to the last 4 turns.
    """)
    ans = st.text_area("Your answer", height=100, placeholder="messages = ...")
    if st.button("Check"):
        if "[-" in ans and ("4" in ans or "8" in ans):
            st.success("✅ Correct — negative slicing keeps the most recent turns.")
        elif ans.strip():
            st.warning("Hint: use negative list slicing  →  `messages[-4:]`")

    st.divider()
    if st.checkbox("✅ Mark Lesson 3 complete"):
        st.balloons()
