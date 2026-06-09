import streamlit as st
from dotenv import load_dotenv
import os
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
# Page Config
st.set_page_config(
    page_title="AI Study Buddy",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI-Powered Study Buddy")
st.write("Learn Smarter with AI 🚀")

# Sidebar
feature = st.sidebar.selectbox(
    "Choose a Feature",
    [
        "Explain Topic",
        "Summarize Notes",
        "Generate Quiz",
        "Generate Flashcards"
    ]
)

# ==========================
# Explain Topic
# ==========================
if feature == "Explain Topic":

    st.header("📖 Explain a Topic")

    topic = st.text_input("Enter Topic")

    if st.button("Explain"):

        try:
            with st.spinner("Thinking..."):

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=f"""
                    Explain {topic} in very simple language.
                    Use examples wherever possible.
                    """
                )

                st.write(response.text)

        except Exception as e:
            st.error(f"Error: {e}")

# ==========================
# Summarize Notes
# ==========================
elif feature == "Summarize Notes":

    st.header("📝 Summarize Notes")

    notes = st.text_area(
        "Paste your notes here",
        height=250
    )

    if st.button("Summarize"):

        try:
            with st.spinner("Creating Summary..."):

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=f"""
                    Summarize these notes.

                    Give:
                    - Key Points
                    - Short Summary
                    - Important Facts

                    Notes:
                    {notes}
                    """
                )

                st.write(response.text)

        except Exception as e:
            st.error(f"Error: {e}")

# ==========================
# Generate Quiz
# ==========================
elif feature == "Generate Quiz":

    st.header("❓ Quiz Generator")

    topic = st.text_input("Quiz Topic")

    if st.button("Generate Quiz"):

        try:
            with st.spinner("Generating Quiz..."):

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=f"""
                    Generate 10 MCQs on {topic}.

                    Include:
                    - Question
                    - 4 Options
                    - Correct Answer
                    """
                )

                st.write(response.text)

        except Exception as e:
            st.error(f"Error: {e}")

# ==========================
# Generate Flashcards
# ==========================
elif feature == "Generate Flashcards":

    st.header("🎴 Flashcard Generator")

    topic = st.text_input("Flashcard Topic")

    if st.button("Generate Flashcards"):

        try:
            with st.spinner("Generating Flashcards..."):

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=f"""
                    Create 10 flashcards on {topic}.

                    Format:

                    Front:
                    Back:
                    """
                )

                st.write(response.text)

        except Exception as e:
            st.error(f"Error: {e}")