# Agent-Chef (AI Engineering – Module 1)

Interactive Streamlit multi-page AI engineering curriculum and multimodal Personal Chef application powered by Groq (`llama3-70b-8192` and `llama-3.2-11b-vision-preview`).

---

## Architecture

```mermaid
flowchart LR
  A["Streamlit Multi-Page App (app.py & pages/)"] --> B["Shared Groq Client & Styles (utils.py)"]
  B --> C["Text & Tool Lessons (llama3-70b-8192)"]
  B --> D["Multimodal & Personal Chef (Pillow + llama-3.2-11b-vision-preview)"]
  C --> E["Interactive Responses (Tools, Memory & Feedback)"]
  D --> E
```

---

## Tech Stack

- **Frontend & Multi-Page UI:** Streamlit (`streamlit>=1.35.0`)
- **LLM & Vision Inference:** Groq SDK (`groq>=0.9.0`) — `llama3-70b-8192` (text lessons) and `llama-3.2-11b-vision-preview` (multimodal & Personal Chef)
- **Image Processing:** Pillow (`Pillow>=10.0.0`)

---

## Quickstart

### 1. Clone & Install

```bash
git clone https://github.com/AdarshVerma21/Agent-Chef.git
cd Agent-Chef
pip install -r requirements.txt
```

### 2. Configure API Key

Get a free API key from [Groq Console](https://console.groq.com) and enter it in the app UI (or export `GROQ_API_KEY` in your environment / Streamlit secrets).

### 3. Run the App

```bash
streamlit run app.py
```

### Repository Structure

```text
Agent-Chef/
├── app.py                                   # Home & course overview
├── utils.py                                 # Shared Groq configuration & UI styles
├── requirements.txt                         # Python dependencies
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
