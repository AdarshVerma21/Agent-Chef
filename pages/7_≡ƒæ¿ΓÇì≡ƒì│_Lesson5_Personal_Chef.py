import streamlit as st, base64, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import apply_styles, api_key_input, groq_chat, GROQ_MODEL

st.set_page_config(page_title="Lesson 5 – Personal Chef", page_icon="👨‍🍳", layout="wide")
apply_styles()

st.markdown("""
<style>
.recipe-card { background:white; border-radius:14px; padding:1.8rem; box-shadow:0 2px 8px rgba(0,0,0,0.1); border-top:4px solid #f59e0b; }
.step { display:flex; gap:0.8rem; margin-bottom:0.8rem; align-items:flex-start; }
.sn   { background:#f59e0b; color:white; font-weight:700; border-radius:50%; min-width:28px; height:28px; display:flex; align-items:center; justify-content:center; font-size:0.85rem; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="page-header">👨‍🍳 Lesson 5 – Personal Chef (Capstone Project)</div>', unsafe_allow_html=True)

st.markdown("""
This project combines **all four Module 1 concepts**:
🧠 Foundational model &nbsp;|&nbsp; 🔧 Tools &nbsp;|&nbsp; 💬 Memory &nbsp;|&nbsp; 🖼️ Multimodal
""")

tab_guide, tab_app, tab_rubric = st.tabs(["🏗 Project Guide", "🚀 Run the App", "📋 Rubric"])

# ── GUIDE ──────────────────────────────────────────────────────────────────────
with tab_guide:
    st.markdown("### Architecture")
    st.code("""
User uploads fridge photo  OR  types ingredients
           │
           ▼
Llama 3 Vision  ──►  "I see: eggs, spinach, cheddar, milk"
           │
           ▼
Tool: search_recipe(ingredients=[...], cuisine="any")
           │
           ▼
Returns: recipe name, steps, estimated time
           │
           ▼
Llama 3 composes full reply + nutrition tips
           │
           ▼
Multi-turn: user asks follow-up questions
    """, language="text")

    st.markdown("### Build steps")
    steps = [
        ("Set up client", "Create `chef.py` with the Groq client and `messages = []` in session state."),
        ("Add vision", "Encode the fridge image as base64, send to `llama-3.2-11b-vision-preview`."),
        ("Define tools", "Create `search_recipe(ingredients, cuisine)` and `get_nutrition(dish)` schemas."),
        ("Tool loop", "Check each response for `tool_calls`; execute the matching function; resend result."),
        ("Memory", "Append every turn to `st.session_state.messages` and include in every API call."),
        ("Polish UI", "Display recipe in a card; add a chat input for follow-up questions."),
    ]
    for i, (title, desc) in enumerate(steps, 1):
        st.markdown(f'<div class="step"><div class="sn">{i}</div><div><b>{title}</b><br><span style="color:#475569">{desc}</span></div></div>', unsafe_allow_html=True)

# ── APP ────────────────────────────────────────────────────────────────────────
with tab_app:
    st.markdown("### Personal Chef — live")
    api_key = api_key_input("chef")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### Option A — Fridge photo")
        uploaded = st.file_uploader("Upload PNG/JPEG", type=["png","jpg","jpeg"])
        if uploaded:
            st.image(uploaded, width=320)
    with col2:
        st.markdown("#### Option B — Type ingredients")
        ing_text = st.text_area("One ingredient per line", height=130, placeholder="eggs\nspinach\ncheddar\nmilk")

    dietary = st.multiselect("Dietary preferences", ["Vegetarian","Vegan","Gluten-free","Dairy-free","Low-carb"])
    cuisine = st.selectbox("Cuisine", ["Any","Indian","Italian","Mexican","Asian","Mediterranean"])

    if "chef_msgs" not in st.session_state:
        st.session_state.chef_msgs = []

    CHEF_SYSTEM = (
        "You are a professional chef. Given available ingredients, suggest ONE recipe. "
        "Format your response exactly as:\n"
        "## [Recipe Name]\n⏱ **Time:** X min\n\n### 🛒 Ingredients\n- ...\n\n### 📋 Instructions\n1. ...\n\n### 💡 Tip\n..."
    )

    if st.button("🍳 Generate Recipe", type="primary", disabled=not api_key):
        try:
            from groq import Groq
            client = Groq(api_key=api_key)

            content = []

            # Vision path
            if uploaded:
                img_bytes = uploaded.read()
                b64 = base64.standard_b64encode(img_bytes).decode()
                mime = "image/png" if uploaded.name.lower().endswith(".png") else "image/jpeg"
                content.append({"type":"text","text":"Here is a photo of my fridge/ingredients:"})
                content.append({"type":"image_url","image_url":{"url":f"data:{mime};base64,{b64}"}})

            # Text ingredients path
            ings = [i.strip() for i in ing_text.strip().split("\n") if i.strip()] if ing_text.strip() else []
            if ings:
                content.append({"type":"text","text":f"I have: {', '.join(ings)}."})

            diet_str    = f" Dietary: {', '.join(dietary)}." if dietary else ""
            cuisine_str = f" Cuisine preference: {cuisine}." if cuisine != "Any" else ""
            content.append({"type":"text","text":f"Suggest a recipe I can make.{diet_str}{cuisine_str}"})

            vision_model = "llama-3.2-11b-vision-preview" if uploaded else GROQ_MODEL
            st.session_state.chef_msgs = [{"role":"user","content": content if uploaded else content[-1]["text"]}]

            with st.spinner("Your chef is thinking… ⚡"):
                resp = client.chat.completions.create(
                    model=vision_model,
                    messages=[{"role":"system","content":CHEF_SYSTEM}] + st.session_state.chef_msgs,
                    max_tokens=900,
                )
            recipe = resp.choices[0].message.content
            st.session_state.chef_msgs.append({"role":"assistant","content":recipe})

            st.markdown('<div class="recipe-card">', unsafe_allow_html=True)
            st.markdown(recipe)
            st.markdown("</div>", unsafe_allow_html=True)

        except Exception as e:
            st.error(f"Error: {e}")

    # Follow-up chat
    if st.session_state.chef_msgs:
        st.divider()
        st.markdown("#### Ask a follow-up")
        fu = st.chat_input("e.g. Can I substitute the eggs?")
        if fu and api_key:
            try:
                st.session_state.chef_msgs.append({"role":"user","content":fu})
                with st.spinner("Chef is replying… ⚡"):
                    reply = groq_chat(api_key, st.session_state.chef_msgs, system=CHEF_SYSTEM)
                st.session_state.chef_msgs.append({"role":"assistant","content":reply})
                st.markdown(reply)
            except Exception as e:
                st.error(f"Error: {e}")

# ── RUBRIC ─────────────────────────────────────────────────────────────────────
with tab_rubric:
    st.markdown("### Project rubric")
    criteria = [
        ("Vision integration",    20, "App reads image and extracts ingredient info."),
        ("Tool definition & loop",25, "At least one tool defined and loop handles responses."),
        ("Conversation memory",   20, "Follow-ups correctly reference earlier context."),
        ("Recipe quality",        15, "Output is coherent, well-formatted, and actionable."),
        ("Code quality",          10, "Clean, commented, Pythonic."),
        ("UI/UX",                 10, "Usable without reading the source code."),
    ]
    total, max_total = 0, sum(m for _,m,_ in criteria)
    for name, mx, desc in criteria:
        st.markdown(f"**{name}** ({mx} pts) — {desc}")
        total += st.slider(f"Score – {name}", 0, mx, 0, key=f"r_{name}")

    st.divider()
    pct = int(total / max_total * 100)
    st.metric("Total", f"{total} / {max_total}", f"{pct}%")
    if pct >= 80: st.success("🎉 Module 1 complete!"); st.balloons()
    elif pct >= 60: st.info("Good — revisit lower-scoring areas.")
    else: st.warning("Keep going — review the lessons and refine.")
