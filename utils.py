"""Shared utilities: styles, Groq client helper."""
import streamlit as st

GROQ_MODEL = "llama3-70b-8192"   # free, fast, high-quality

STYLES = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background: #f8fafc; }
.page-header {
    font-family: 'Space Grotesk', sans-serif;
    color: #0f172a;
    font-size: 2rem;
    font-weight: 700;
    border-bottom: 3px solid #6366f1;
    padding-bottom: 0.4rem;
    margin-bottom: 1.5rem;
}
.concept-box {
    background: #eef2ff;
    border-left: 4px solid #6366f1;
    padding: 1rem 1.2rem;
    border-radius: 8px;
    margin-bottom: 1rem;
    color: #3730a3;
}
.warn-box {
    background: #fef3c7;
    border-left: 4px solid #f59e0b;
    padding: 1rem 1.2rem;
    border-radius: 8px;
    margin-bottom: 1rem;
    color: #78350f;
}
.card {
    background: white;
    border-radius: 12px;
    padding: 1.2rem 1.4rem;
    box-shadow: 0 1px 4px rgba(0,0,0,0.08);
    border-left: 4px solid #6366f1;
    margin-bottom: 1rem;
}
.card h3 { font-family:'Space Grotesk',sans-serif; color:#0f172a; margin-bottom:0.3rem; }
.card p  { color:#475569; line-height:1.6; margin:0; }
.badge {
    display:inline-block; font-size:0.72rem; font-weight:700;
    padding:2px 10px; border-radius:999px; margin-bottom:0.6rem;
    text-transform:uppercase; letter-spacing:0.05em;
}
.badge-lesson  { background:#e0e7ff; color:#4338ca; }
.badge-module  { background:#f1f5f9; color:#475569; }
.badge-project { background:#fce7f3; color:#9d174d; }
</style>
"""

def apply_styles():
    st.markdown(STYLES, unsafe_allow_html=True)

def groq_chat(api_key: str, messages: list, system: str = "", max_tokens: int = 1024) -> str:
    """Call Groq chat completions. Returns assistant text or raises."""
    from groq import Groq
    client = Groq(api_key=api_key)
    full_messages = []
    if system:
        full_messages.append({"role": "system", "content": system})
    full_messages.extend(messages)
    resp = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=full_messages,
        max_tokens=max_tokens,
    )
    return resp.choices[0].message.content

def api_key_input(key_suffix: str = "") -> str:
    """Render a Groq API key input and return the value."""
    k = st.text_input(
        "Groq API Key",
        type="password",
        placeholder="gsk_…  (free at console.groq.com)",
        key=f"groq_key_{key_suffix}",
        help="Get a free key at https://console.groq.com",
    )
    if not k:
        st.info("👉 Get a **free** Groq API key at [console.groq.com](https://console.groq.com) — no credit card needed.")
    return k
