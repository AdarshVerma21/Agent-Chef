import streamlit as st, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import apply_styles, api_key_input, GROQ_MODEL

st.set_page_config(page_title="Lesson 2 – Tools", page_icon="🔧", layout="wide")
apply_styles()
st.markdown('<div class="page-header">🔧 Lesson 2 – Tools (Function Calling)</div>', unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["📖 Concept", "💻 Tool Loop Demo", "✏️ Exercise"])

with tab1:
    st.markdown("### What are Tools?")
    st.markdown("""
Tools (also called *function calling*) let the model **request an action** and receive
the result — bridging language understanding with real-world execution.

The loop:
1. You describe available tools in the API request
2. The model returns a `tool_calls` block when it wants to use one
3. Your code runs the real function and sends back the result
4. The model composes its final reply using the data
    """)

    st.markdown("### Tool definition (Groq / OpenAI format)")
    st.code('''{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Return current weather for a city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "City name, e.g. London"}
            },
            "required": ["city"]
        }
    }
}''', language="json")

    st.markdown('<div class="concept-box">💡 Write descriptions as if explaining to a colleague — the model uses the description (not the parameter names) to decide when to call a tool.</div>', unsafe_allow_html=True)
    st.markdown('<div class="warn-box">⚠️ Always validate tool inputs before executing. The model can produce well-formed but logically wrong arguments.</div>', unsafe_allow_html=True)

with tab2:
    st.markdown("### Minimal tool loop with Groq")
    st.code('''
from groq import Groq
import json

client = Groq(api_key="YOUR_KEY")

tools = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Return temperature for a city.",
        "parameters": {
            "type": "object",
            "properties": {"city": {"type": "string"}},
            "required": ["city"],
        },
    },
}]

# Turn 1 — model decides to call the tool
r1 = client.chat.completions.create(
    model="llama3-70b-8192",
    messages=[{"role": "user", "content": "Weather in Paris?"}],
    tools=tools,
    tool_choice="auto",
)

tool_call = r1.choices[0].message.tool_calls[0]
city = json.loads(tool_call.function.arguments)["city"]

# Execute the real function (mock here)
weather = json.dumps({"city": city, "temp_c": 18, "condition": "Cloudy"})

# Turn 2 — send result back
r2 = client.chat.completions.create(
    model="llama3-70b-8192",
    messages=[
        {"role": "user",      "content": "Weather in Paris?"},
        r1.choices[0].message,                          # assistant turn with tool_calls
        {"role": "tool", "tool_call_id": tool_call.id, "content": weather},
    ],
    tools=tools,
)
print(r2.choices[0].message.content)
    ''', language="python")

    st.markdown("### Simulate a tool call")
    api_key = api_key_input("l2")
    city = st.text_input("City for weather query", value="Mumbai")

    if st.button("Run tool loop ⚡", disabled=not api_key):
        try:
            from groq import Groq
            client = Groq(api_key=api_key)
            tools = [{
                "type": "function",
                "function": {
                    "name": "get_weather",
                    "description": "Return current temperature for a city.",
                    "parameters": {
                        "type": "object",
                        "properties": {"city": {"type": "string"}},
                        "required": ["city"],
                    },
                },
            }]
            with st.spinner("Turn 1 — asking model…"):
                r1 = client.chat.completions.create(
                    model=GROQ_MODEL,
                    messages=[{"role": "user", "content": f"What's the weather in {city}?"}],
                    tools=tools, tool_choice="auto", max_tokens=256,
                )

            msg = r1.choices[0].message
            if msg.tool_calls:
                tc = msg.tool_calls[0]
                args = json.loads(tc.function.arguments)
                st.info(f"🔧 Model called `get_weather` with: `{args}`")

                # Mock result
                mock_result = json.dumps({"city": args.get("city", city), "temp_c": 27, "condition": "Sunny", "humidity": "65%"})
                st.json(json.loads(mock_result))

                with st.spinner("Turn 2 — sending tool result…"):
                    r2 = client.chat.completions.create(
                        model=GROQ_MODEL,
                        messages=[
                            {"role": "user", "content": f"What's the weather in {city}?"},
                            msg,
                            {"role": "tool", "tool_call_id": tc.id, "content": mock_result},
                        ],
                        tools=tools, max_tokens=256,
                    )
                st.success("Final response:")
                st.markdown(r2.choices[0].message.content)
            else:
                st.warning("Model didn't call the tool. Try a more explicit question.")
        except Exception as e:
            st.error(f"Error: {e}")

with tab3:
    st.markdown("### Mini-exercise")
    st.markdown("""
Write the **full JSON tool definition** for a `search_recipe` tool that accepts:
- `ingredient` (string, required) — the main ingredient
- `cuisine` (string, optional) — the cuisine type
    """)
    schema_input = st.text_area("Your JSON", height=220, placeholder='{"type": "function", "function": {...}}')
    if st.button("Validate"):
        try:
            p = json.loads(schema_input)
            fn = p.get("function", {})
            checks = [
                (p.get("type") == "function",                  "Top-level type is 'function'"),
                (fn.get("name") == "search_recipe",            "Name is 'search_recipe'"),
                ("description" in fn,                          "Has description"),
                ("parameters" in fn,                           "Has parameters"),
                ("ingredient" in json.dumps(fn),               "Includes 'ingredient'"),
                ("cuisine" in json.dumps(fn),                  "Includes 'cuisine'"),
            ]
            for ok, msg in checks:
                (st.success if ok else st.warning)(("✅ " if ok else "⚠️ Missing: ") + msg)
        except json.JSONDecodeError as e:
            st.error(f"Invalid JSON: {e}")

    st.divider()
    if st.checkbox("✅ Mark Lesson 2 complete"):
        st.balloons()
