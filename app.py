import streamlit as st, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from utils import apply_styles

st.set_page_config(page_title="AI Course – Module 1", page_icon="🤖", layout="wide", initial_sidebar_state="expanded")
apply_styles()

st.markdown("""
<style>
[data-testid="stSidebar"] { background: #1e1b4b; }
[data-testid="stSidebar"] * { color: #e0e7ff !important; }
.hero {
    background: linear-gradient(135deg, #1e1b4b 0%, #312e81 60%, #6366f1 100%);
    padding: 3rem 2.5rem; border-radius: 16px; color: white; margin-bottom: 2rem;
}
.hero h1 { font-family:'Space Grotesk',sans-serif; font-size:2.4rem; font-weight:700; margin-bottom:0.5rem; }
.hero p  { font-size:1.1rem; opacity:0.85; margin:0; }
.groq-badge {
    display:inline-flex; align-items:center; gap:6px;
    background:#f97316; color:white; font-weight:700; font-size:0.8rem;
    padding:4px 12px; border-radius:999px; margin-top:1rem;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>🤖 AI Engineering – Module 1</h1>
    <p>Build production AI applications: Foundational Models, Tools, Memory & Multimodal APIs.</p>
    <div class="groq-badge">⚡ Powered by Groq — free & blazing fast</div>
</div>
""", unsafe_allow_html=True)

st.markdown("### Course Contents")

items = [
    ("📖 Module 1 Introduction",        "lesson",   "Start here — goals, prerequisites, and what you will build."),
    ("📚 Module 1 Resources",           "module",   "Curated papers, docs, and tools referenced throughout Module 1."),
    ("🧠 Lesson 1 · Foundational Models","lesson",  "LLM architecture, providers, and calling the Groq API."),
    ("🔧 Lesson 2 · Tools",             "lesson",   "Function calling, tool loops, and input validation."),
    ("💬 Lesson 3 · Short-Term Memory", "lesson",   "Context windows, conversation history, and memory management."),
    ("🖼️ Lesson 4 · Multimodal Messages","lesson",  "Images and documents in a single API call."),
    ("👨‍🍳 Lesson 5 · Personal Chef",    "project",  "Capstone: multimodal recipe assistant built end-to-end."),
    ("📝 Module 1 Feedback",            "module",   "Share what worked, what confused you, and what to improve."),
]

cols = st.columns(2)
for i, (title, kind, desc) in enumerate(items):
    with cols[i % 2]:
        st.markdown(f"""
        <div class="card">
            <div class="badge badge-{kind}">{kind}</div>
            <h3>{title}</h3>
            <p>{desc}</p>
        </div>""", unsafe_allow_html=True)

st.info("👈 Use the **sidebar** to navigate between lessons.")
st.caption("Model: llama3-70b-8192 via Groq  •  Free tier: 14 400 requests / day")
