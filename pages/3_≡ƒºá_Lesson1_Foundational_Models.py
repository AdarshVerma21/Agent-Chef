import streamlit as st, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import apply_styles, api_key_input, groq_chat, GROQ_MODEL

st.set_page_config(page_title="Lesson 1 – Foundational Models", page_icon="🧠", layout="wide")
apply_styles()
st.markdown('<div class="page-header">🧠 Lesson 1 – Foundational Models</div>', unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["📖 Concept", "💻 Code & Playground", "✏️ Exercise"])

with tab1:
    st.markdown("### What is a Foundational Model?")
    st.markdown("""
A **foundational model** is a large neural network trained on broad data at scale,
designed to be adapted to many downstream tasks without retraining from scratch.

Key properties:
- **Emergent capabilities** — abilities not explicitly trained, e.g. multi-step reasoning
- **In-context learning** — learns from examples in the prompt, no weight updates
- **Transfer** — a single model handles translation, code, math, and more
    """)

    st.markdown("### The Chat Completions API")
    st.markdown("""
Groq (and most providers) use a **messages** abstraction:

| Role | Purpose |
|---|---|
| `system` | Persistent instructions shaping the model's behaviour |
| `user` | The human's turn |
| `assistant` | The model's turn |

You send an ordered list; the model appends its response.
    """)

    st.markdown('<div class="concept-box">💡 <b>Key insight:</b> The model is stateless — it has no memory between API calls. Conversation history is always your responsibility.</div>', unsafe_allow_html=True)

    st.markdown("### Free models on Groq")
    st.dataframe({
        "Model":          ["llama3-70b-8192", "llama3-8b-8192", "mixtral-8x7b-32768", "gemma2-9b-it"],
        "Context":        ["8 192 tokens",    "8 192 tokens",   "32 768 tokens",       "8 192 tokens"],
        "Speed":          ["~330 t/s",        "~750 t/s",       "~500 t/s",            "~500 t/s"],
        "Best for":       ["Quality answers", "Quick tasks",    "Long documents",      "Instruction following"],
    }, use_container_width=True, hide_index=True)

with tab2:
    st.markdown("### Calling Llama 3 via Groq")
    st.code('''
from groq import Groq

client = Groq(api_key="YOUR_GROQ_KEY")   # free at console.groq.com

response = client.chat.completions.create(
    model="llama3-70b-8192",
    messages=[
        {"role": "system",  "content": "You are a helpful AI tutor."},
        {"role": "user",    "content": "Explain transformers in one paragraph."},
    ],
    max_tokens=512,
)

print(response.choices[0].message.content)
    ''', language="python")

    st.markdown("### ⚡ Live playground")
    api_key = api_key_input("l1")
    system  = st.text_input("System prompt", value="You are a concise AI tutor.")
    user_msg = st.text_area("Your message", value="Explain what a large language model is in 2 sentences.", height=80)

    if st.button("Send to Llama 3 ✨", disabled=not api_key):
        try:
            with st.spinner("Groq is thinking… ⚡"):
                reply = groq_chat(api_key, [{"role":"user","content":user_msg}], system=system)
            st.success("Response:")
            st.markdown(reply)
        except Exception as e:
            st.error(f"Error: {e}")

with tab3:
    st.markdown("### Mini-exercise")
    st.markdown("""
Modify the code snippet so that:
1. The **system prompt** tells the model to respond only in bullet points
2. The user asks: *"What are 3 facts about the Transformer architecture?"*
3. You print **both** the model name and the response text
    """)
    answer = st.text_area("Paste your solution here", height=200)
    if st.button("Check answer"):
        checks = [
            ("system" in answer,                                    "System prompt present"),
            ("bullet" in answer.lower() or "•" in answer,          "Bullet instruction found"),
            ("Transformer" in answer,                               "Correct question included"),
            ("model" in answer,                                     "Model name referenced"),
        ]
        for ok, msg in checks:
            (st.success if ok else st.warning)(("✅ " if ok else "⚠️ Missing: ") + msg)

    st.divider()
    if st.checkbox("✅ Mark Lesson 1 complete"):
        st.balloons()
