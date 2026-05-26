# app.py

from dotenv import load_dotenv
import os
import ollama
import streamlit as st

# Load .env file
load_dotenv()

MODEL_NAME = os.getenv("MODEL_NAME")

# Streamlit page settings
st.set_page_config(
    page_title="Fake News Detector",
    page_icon="📰",
    layout="centered"
)

# Title
st.title("📰 Fake News Detector")
st.write("Detect whether news is REAL, FAKE, MISLEADING, or UNVERIFIED using Ollama AI")

# Input box
news_text = st.text_area(
    "Enter News Text",
    height=200,
    placeholder="Paste your news article here..."
)

# Detect button
if st.button("Detect News"):

    if news_text.strip() == "":
        st.warning("Please enter some news text.")
    
    else:

        with st.spinner("Analyzing News..."):

            prompt = f"""
You are an AI fake news detection assistant.

Your task:
- Analyze whether the news looks REAL, FAKE, MISLEADING, or UNVERIFIED.
- Do NOT assume something is fake just because it mentions a future date.
- If you are uncertain, say UNVERIFIED instead of FAKE.
- Use reasoning based on:
  - credibility
  - sensational language
  - logical consistency
  - lack of evidence
  - impossible claims
  - known facts

Reply ONLY in this format:

Prediction: <REAL/FAKE/MISLEADING/UNVERIFIED>

Confidence: <0-100>%

Reason: <short explanation>

News:
{news_text}
"""

            try:

                response = ollama.chat(
                    model=MODEL_NAME,
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )

                result = response["message"]["content"]

                st.success("Analysis Complete ✅")

                st.subheader("Result")
                st.code(result)

            except Exception as e:
                st.error(f"Error: {e}")