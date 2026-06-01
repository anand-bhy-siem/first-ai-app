import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

SYSTEM_PROMPT = """
You are a helpful AI work assistant.
Your job is to support professional office productivity tasks.
Be clear, concise, practical, and professional.
If the input is incomplete, make a reasonable assumption and mention it briefly.
"""

TASK_PROMPTS = {
    "Summarize": "Summarize the content into short, easy-to-read bullet points.",
    "Rewrite professionally": "Rewrite the content in a polished and professional tone.",
    "Draft an email": "Turn the content into a professional email with a subject line and body.",
    "Extract action items": "Extract action items from the content. If owners are not clear, mark them as TBD.",
}


def get_client():
    if not API_KEY:
        raise ValueError("OPENAI_API_KEY is missing. Please add it to your .env file.")
    return OpenAI(api_key=API_KEY)


def generate_response(task, tone, user_text):
    client = get_client()

    prompt = f"""
Task: {task}
Tone: {tone}

Instruction:
{TASK_PROMPTS[task]}

Input:
{user_text}
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        temperature=0.3,
    )

    return response.choices[0].message.content


st.set_page_config(page_title="First AI App", page_icon="🤖", layout="centered")

st.title("🤖 First AI App - Work Assistant")
st.write("Use AI to summarize, rewrite, draft emails, and extract action items.")

with st.sidebar:
    st.header("Settings")
    task = st.selectbox("Choose a task", list(TASK_PROMPTS.keys()))
    tone = st.selectbox("Choose a tone", ["Professional", "Friendly", "Concise", "Executive"])
    st.caption(f"Model: {MODEL}")

user_text = st.text_area(
    "Enter your text",
    height=250,
    placeholder="Paste meeting notes, draft content, or rough thoughts here...",
)

if "history" not in st.session_state:
    st.session_state.history = []

if st.button("Generate"):
    if not user_text.strip():
        st.warning("Please enter some text first.")
    else:
        try:
            with st.spinner("Generating response..."):
                result = generate_response(task, tone, user_text)

            st.success("Done")
            st.subheader("Output")
            st.write(result)

            st.session_state.history.insert(
                0,
                {
                    "task": task,
                    "tone": tone,
                    "input": user_text,
                    "output": result,
                },
            )

        except Exception as e:
            st.error(f"Error: {e}")

if st.session_state.history:
    st.divider()
    st.subheader("Recent history")

    for i, item in enumerate(st.session_state.history[:5], start=1):
        with st.expander(f"{i}. {item['task']} | {item['tone']}"):
            st.markdown("**Input**")
            st.write(item["input"])
            st.markdown("**Output**")
            st.write(item["output"])
