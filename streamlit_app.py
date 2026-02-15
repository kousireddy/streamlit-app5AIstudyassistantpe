import os
import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load API key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("GOOGLE_API_KEY not found in .env file")
    st.stop()

# Page configuration
st.set_page_config(page_title="AI Study Assistant", page_icon="")

st.title("AI Study Assistant")
st.write("Generate explanations instantly using AI")

# User Inputs
topic = st.text_input("Enter Topic")

level = st.selectbox(
    "Select Difficulty Level",
    ["Beginner", "Intermediate", "Advanced"]
)

format_type = st.selectbox(
    "Select Output Format",
    ["Paragraph", "Bullet Points", "Q&A"]
)

prompt_type = st.radio(
    "Choose Explanation Style",
    ["simple", "advanced"]
)

# Generate button
if st.button("Generate Explanation"):

    if topic.strip() == "":
        st.warning("Please enter a topic.")
    else:
        # Read selected prompt file
        prompt_file_path = f"prompts/{prompt_type}.txt"

        try:
            with open(prompt_file_path, "r", encoding="utf-8") as file:
                template = file.read()
        except FileNotFoundError:
            st.error("Prompt file not found.")
            st.stop()

        # Replace variables
        prompt = template.format(
            topic=topic,
            level=level,
            format_type=format_type
        )

        # Initialize model
        llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.7,
            google_api_key=api_key
        )

        # Generate response
        with st.spinner("Generating explanation..."):
            response = llm.invoke(prompt)

        st.success("Done!")
        st.markdown("### 📖 Output")
        st.write(response.content)
