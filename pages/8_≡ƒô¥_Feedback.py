import streamlit as st, json, sys, os
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import apply_styles

st.set_page_config(page_title="Feedback", page_icon="📝", layout="wide")
apply_styles()

st.markdown("""
<style>
.ty { background:linear-gradient(135deg,#1e1b4b,#6366f1); color:white; border-radius:14px; padding:2rem; text-align:center; }
.ty h2 { font-family:'Space Grotesk',sans-serif; font-size:1.8rem; margin-bottom:0.5rem; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="page-header">📝 Module 1 – Feedback</div>', unsafe_allow_html=True)
st.markdown("Your feedback shapes the next version of this course. All fields are optional.")

with st.form("fb"):
    st.markdown("### Overall")
    overall = st.slider("Rate Module 1 overall", 1, 10, 8)
    st.caption("⭐" * overall + "☆" * (10 - overall))

    st.markdown("### Lesson ratings")
    cols = st.columns(2)
    ratings = {}
    lessons = [
        ("Foundational Models", "Was the LLM concept and API clear?"),
        ("Tools",               "Did you understand function calling?"),
        ("Short-Term Memory",   "Can you explain context window management?"),
        ("Multimodal Messages", "Did you successfully send an image to the model?"),
        ("Personal Chef",       "Did the project feel achievable?"),
    ]
    opts = ["😕 Confusing","😐 OK","🙂 Good","😄 Great"]
    for i, (name, help_txt) in enumerate(lessons):
        with cols[i % 2]:
            ratings[name] = st.select_slider(name, options=opts, value="🙂 Good", help=help_txt)

    st.markdown("### Open questions")
    worked   = st.text_area("What worked well?", height=90)
    confused = st.text_area("What was confusing or needs improvement?", height=90)
    add      = st.text_area("What should be added?", height=70)

    st.markdown("### About you")
    exp = st.radio("Experience before this course",
                   ["Beginner (new to Python)","Intermediate (comfortable with Python)","Advanced (built ML systems)"],
                   horizontal=True)
    hrs = st.number_input("Hours spent on Module 1", min_value=0.5, max_value=50.0, value=6.0, step=0.5)

    submitted = st.form_submit_button("Submit feedback 🚀", type="primary")

if submitted:
    fb = {
        "timestamp": datetime.now().isoformat(),
        "overall": overall, "ratings": ratings,
        "worked": worked, "confused": confused, "add": add,
        "experience": exp, "hours": hrs,
    }
    try:
        with open("feedback_log.jsonl","a") as f:
            f.write(json.dumps(fb) + "\n")
    except Exception:
        pass

    st.markdown('<div class="ty"><h2>🙏 Thank you!</h2><p>Your feedback has been recorded and will be reviewed before the next module.</p></div>', unsafe_allow_html=True)
    st.balloons()
    with st.expander("📄 What was submitted"):
        st.json(fb)
