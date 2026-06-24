import streamlit as st, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import apply_styles

st.set_page_config(page_title="Introduction", page_icon="📖", layout="wide")
apply_styles()

st.markdown('<div class="page-header">📖 Module 1 – Introduction</div>', unsafe_allow_html=True)

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### What you will learn")
    st.markdown("""
- **Call production LLMs** (Llama 3 via Groq) with the chat completions API
- **Define and invoke tools** so the model can act on the real world
- **Manage short-term memory** across multi-turn conversations
- **Send multimodal payloads** — text and images in one request
- **Ship a working project** — a Personal Chef assistant — from scratch
    """)

    st.markdown("### Prerequisites")
    st.markdown("""
- Basic Python (functions, classes, `async`/`await`)
- Comfortable reading JSON
- A **free** Groq API key from [console.groq.com](https://console.groq.com)
    """)

    st.markdown("### Module structure")
    st.markdown("""
Each lesson contains:
1. **Concept explainer** — the *why* before the *how*
2. **Code walkthrough** — annotated, runnable snippets
3. **Mini-exercise** — a small task to confirm understanding

Lesson 5 is the capstone that weaves all four concepts together.
    """)

with col2:
    st.markdown("### At a glance")
    for label, value in [
        ("⏱ Estimated time", "6 – 8 hours"),
        ("🧩 Lessons", "4 + 1 project"),
        ("🏗 Project", "Personal Chef AI"),
        ("⚡ API", "Groq (free)"),
        ("🤖 Model", "Llama 3 70B"),
    ]:
        st.markdown(f'<div class="concept-box"><b>{label}:</b> {value}</div>', unsafe_allow_html=True)

    st.divider()
    st.markdown("### Your progress")
    p = st.slider("How far are you? (%)", 0, 100, 0, 5)
    st.progress(p / 100)
    if p == 100:
        st.success("🎉 Introduction complete!")
