import streamlit as st
import json

from agent import solve
from llm import MockLLM

# MUST be first Streamlit command
st.set_page_config(page_title="Multi-Step Reasoning Agent", layout="centered")

# Custom CSS for JSON block
st.markdown(
    """
    <style>
    .json-block {
        background-color: #0d1117;   /* black background */
        color: #e6edf3;              /* light text */
        padding: 20px;
        border-radius: 12px;
        border-left: 6px solid #00ff9c;
        font-family: Consolas, monospace;
        font-size: 14px;
        white-space: pre-wrap;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
    }
    </style>
    """,
    unsafe_allow_html=True
)


# UI
st.title("🤖 Multi-Step Reasoning Agent")
st.write("Ask a question and get a verified JSON response.")

# Initialize LLM
llm = MockLLM()

# Input box (ChatGPT-like)
question = st.text_input(
    "Enter your question",
    placeholder="e.g. Train leaves at 14:30 and arrives at 18:05"
)

# Button
if st.button("Ask"):
    if question.strip() == "":
        st.warning("Please enter a question.")
    else:
        result = solve(question, llm)

        st.subheader("✅ Final JSON Output")

        st.markdown(
            f"""
            <div class="json-block">
                <pre>{json.dumps(result, indent=2)}</pre>
            </div>
            """,
            unsafe_allow_html=True
        )
