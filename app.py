import streamlit as st
from google import genai
import os
from dotenv import load_dotenv

# -------------------------------
# Load environment variables
# -------------------------------
load_dotenv()

# Initialize Gemini Client
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# -------------------------------
# Streamlit Page Configuration
# -------------------------------
st.set_page_config(
    page_title="TransLingua",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 TransLingua: AI-Powered Multi-Language Translator")
st.write("Translate text instantly using Google Gemini AI")

# -------------------------------
# Supported Languages
# -------------------------------
languages = [
    "English",
    "Hindi",
    "French",
    "Spanish",
    "German",
    "Telugu",
    "Tamil",
    "Kannada",
    "Malayalam",
    "Marathi",
    "Chinese",
    "Japanese",
    "Korean",
    "Arabic",
    "Portuguese",
    "Russian"
]

# -------------------------------
# User Inputs
# -------------------------------
input_text = st.text_area(
    "Enter text to translate:",
    placeholder="Type or paste text here..."
)

source_language = st.selectbox("Select Source Language", languages)
target_language = st.selectbox("Select Target Language", languages)

# -------------------------------
# Translate Button
# -------------------------------
if st.button("Translate"):
    if input_text.strip() == "":
        st.warning("⚠️ Please enter text to translate.")
    else:
        with st.spinner("Translating using Gemini AI..."):

            # Prompt for Gemini
            prompt = f"""
            Translate the following text from {source_language} to {target_language}.
            Ensure the translation is accurate, clear, and contextually correct.

            Text:
            {input_text}
            """

            # Gemini API call (CORRECT USAGE)
            response = client.models.generate_content(
                model="models/gemini-flash-latest",
                contents=prompt
            )

            # Display Output
            st.success("✅ Translated Text:")
            st.write(response.text)

# -------------------------------
# Footer
# -------------------------------
st.markdown("---")
st.caption("Powered by Google Gemini & Streamlit")
