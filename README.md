# AI Engineering Course – Module 1 (Groq Edition)

Fully free — powered by [Groq](https://console.groq.com) + Llama 3.

## Quick start

```bash
pip install -r requirements.txt
streamlit run app.py
```

Get your **free** Groq API key at → https://console.groq.com  
No credit card required. 14 400 requests / day on the free tier.

## Structure

```
ai_course_groq/
├── app.py                                   # Home / overview
├── utils.py                                 # Shared Groq helper + styles
├── requirements.txt
└── pages/
    ├── 1_📖_Introduction.py
    ├── 2_📚_Resources.py
    ├── 3_🧠_Lesson1_Foundational_Models.py
    ├── 4_🔧_Lesson2_Tools.py
    ├── 5_💬_Lesson3_Memory.py
    ├── 6_🖼️_Lesson4_Multimodal.py
    ├── 7_👨‍🍳_Lesson5_Personal_Chef.py
    └── 8_📝_Feedback.py
```

## Models used (all free)

| Page | Model |
|------|-------|
| All text lessons | `llama3-70b-8192` |
| Lesson 4 + Chef (vision) | `llama-3.2-11b-vision-preview` |

## Deploy on Streamlit Community Cloud

1. Push this folder to a public GitHub repo
2. Go to https://share.streamlit.io → **New app** → select `app.py`
3. (Optional) Add your key as a secret:
   ```toml
   GROQ_API_KEY = "gsk_..."
   ```
   Then in `utils.py` replace the input field with:
   ```python
   import os
   api_key = os.environ.get("GROQ_API_KEY", "")
   ```
