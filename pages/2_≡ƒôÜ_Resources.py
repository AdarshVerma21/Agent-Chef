import streamlit as st, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import apply_styles

st.set_page_config(page_title="Resources", page_icon="📚", layout="wide")
apply_styles()

st.markdown("""
<style>
.rc { background:white; border-radius:10px; padding:1rem 1.2rem; box-shadow:0 1px 4px rgba(0,0,0,0.08); margin-bottom:0.8rem; }
.rc h4 { margin:0 0 0.2rem 0; color:#0f172a; }
.rc p  { margin:0; color:#475569; font-size:0.9rem; }
.b { display:inline-block; font-size:0.7rem; font-weight:700; padding:2px 8px; border-radius:999px; margin-right:6px; text-transform:uppercase; }
.b-doc   { background:#e0e7ff; color:#4338ca; }
.b-paper { background:#fce7f3; color:#9d174d; }
.b-video { background:#dcfce7; color:#166534; }
.b-tool  { background:#fef3c7; color:#92400e; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="page-header">📚 Module 1 – Resources</div>', unsafe_allow_html=True)

resources = {
    "Documentation": [
        ("Groq API Docs",                    "doc",   "REST + SDK reference for chat completions, models, and limits.",   "https://console.groq.com/docs"),
        ("LangChain Quickstart",             "doc",   "High-level abstractions for chains, agents, and memory.",          "https://python.langchain.com/docs/get_started/quickstart"),
        ("Meta Llama 3 Model Card",          "doc",   "Architecture, training details, and safety notes for Llama 3.",    "https://ai.meta.com/blog/meta-llama-3/"),
    ],
    "Papers": [
        ("Attention Is All You Need (2017)", "paper", "The original Transformer architecture paper.",                     "https://arxiv.org/abs/1706.03762"),
        ("Toolformer (2023)",                "paper", "Teaching models to use external tools via self-supervised learning.","https://arxiv.org/abs/2302.04761"),
        ("ReAct: Synergizing Reasoning…",   "paper", "Combines chain-of-thought reasoning with action loops.",            "https://arxiv.org/abs/2210.03629"),
    ],
    "Videos": [
        ("Andrej Karpathy – Intro to LLMs", "video", "1-hour visual explainer of how large models are built and work.",  "https://www.youtube.com/watch?v=zjkBMFhNj_g"),
        ("Function Calling Deep-dive",       "video", "Hands-on walkthrough of tool/function calling patterns.",          "https://www.youtube.com/watch?v=0lOSvOoF2to"),
    ],
    "Tools & Libraries": [
        ("groq-python SDK",                  "tool",  "Official Python client for the Groq API.",                         "https://github.com/groq/groq-python"),
        ("Pydantic v2",                      "tool",  "Schema validation for tool inputs and API responses.",             "https://docs.pydantic.dev"),
        ("Pillow (PIL)",                     "tool",  "Image processing — resize before encoding to base64.",             "https://pillow.readthedocs.io"),
    ],
}

bc = {"doc":"b-doc","paper":"b-paper","video":"b-video","tool":"b-tool"}
bl = {"doc":"Docs","paper":"Paper","video":"Video","tool":"Library"}

search = st.text_input("🔍 Filter resources", placeholder="e.g. tool, memory, transformer…")

for cat, items in resources.items():
    st.markdown(f"### {cat}")
    for title, kind, desc, url in items:
        if search and search.lower() not in (title+desc+kind).lower():
            continue
        st.markdown(f"""
        <div class="rc">
            <span class="b {bc[kind]}">{bl[kind]}</span>
            <h4><a href="{url}" target="_blank" style="color:#4338ca;text-decoration:none;">{title} ↗</a></h4>
            <p>{desc}</p>
        </div>""", unsafe_allow_html=True)
