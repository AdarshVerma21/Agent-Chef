import streamlit as st, base64, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import apply_styles, api_key_input

st.set_page_config(page_title="Lesson 4 – Multimodal", page_icon="🖼️", layout="wide")
apply_styles()
st.markdown('<div class="page-header">🖼️ Lesson 4 – Multimodal Messages</div>', unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["📖 Concept", "💻 Image Analyser", "✏️ Exercise"])

with tab1:
    st.markdown("### Beyond text")
    st.markdown("""
Modern LLMs accept a **content array** where each element can be a different modality:

| Type | What you send |
|---|---|
| `text` | A plain string |
| `image_url` | A URL or base-64 data URI |

You can mix freely: *"Here are two charts [img1] [img2] — compare them."*
    """)

    st.markdown("### Content block structure (Groq vision)")
    st.code('''
messages = [{
    "role": "user",
    "content": [
        {
            "type": "text",
            "text": "What ingredients do you see in this fridge photo?"
        },
        {
            "type": "image_url",
            "image_url": {
                "url": "data:image/jpeg;base64,<BASE64_STRING>"
            }
        }
    ]
}]
    ''', language="python")

    st.markdown('<div class="concept-box">💡 Groq supports vision via <b>llava-v1.5-7b-4096-preview</b> and <b>llama-3.2-11b-vision-preview</b> — both free.</div>', unsafe_allow_html=True)
    st.markdown('<div class="warn-box">⚠️ Resize large images before encoding — smaller = fewer tokens = faster + cheaper.</div>', unsafe_allow_html=True)

    st.markdown("### Use cases")
    for title, desc in [
        ("📊 Chart analysis", "Ask the model to interpret a graph and extract key figures."),
        ("🍕 Recipe from photo", "Send a fridge photo; receive a recipe suggestion."),
        ("📄 Document reading", "Upload a screenshot of a form; extract the fields as JSON."),
    ]:
        st.markdown(f'<div class="card"><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)

with tab2:
    st.markdown("### Upload an image — ask the model about it")
    st.info("Uses `llama-3.2-11b-vision-preview` (free Groq vision model)")

    api_key  = api_key_input("l4")
    uploaded = st.file_uploader("Upload PNG or JPEG", type=["png","jpg","jpeg"])
    question = st.text_input("Your question", value="Describe this image in detail.")

    if uploaded:
        st.image(uploaded, caption="Uploaded image", width=420)

    if st.button("Analyse ⚡", disabled=not (api_key and uploaded)):
        try:
            from groq import Groq
            img_bytes = uploaded.read()
            b64 = base64.standard_b64encode(img_bytes).decode()
            mime = "image/png" if uploaded.name.lower().endswith(".png") else "image/jpeg"

            client = Groq(api_key=api_key)
            with st.spinner("Analysing… ⚡"):
                resp = client.chat.completions.create(
                    model="llama-3.2-11b-vision-preview",
                    messages=[{
                        "role": "user",
                        "content": [
                            {"type": "text", "text": question},
                            {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}},
                        ],
                    }],
                    max_tokens=512,
                )
            st.success("Model's analysis:")
            st.markdown(resp.choices[0].message.content)
        except Exception as e:
            st.error(f"Error: {e}")

with tab3:
    st.markdown("### Mini-exercise")
    st.markdown("""
Write a Python function `image_to_content_block(path: str) -> dict` that:
1. Reads an image file from disk
2. Base-64 encodes it
3. Detects PNG vs JPEG from the file extension
4. Returns the correct Groq `image_url` content block
    """)
    ans = st.text_area("Your function", height=200, placeholder="def image_to_content_block(path):\n    ...")
    if st.button("Check solution"):
        checks = [
            ("base64"  in ans,                            "Uses base64 encoding"),
            ("open("   in ans or "read(" in ans,          "Reads the file"),
            ("png"     in ans.lower(),                    "Handles PNG"),
            ("jpeg"    in ans.lower() or "jpg" in ans.lower(), "Handles JPEG"),
            ("image_url" in ans,                          "Returns image_url block"),
            ("return"  in ans,                            "Has a return statement"),
        ]
        for ok, msg in checks:
            (st.success if ok else st.warning)(("✅ " if ok else "⚠️ Missing: ") + msg)

    st.divider()
    if st.checkbox("✅ Mark Lesson 4 complete"):
        st.balloons()
