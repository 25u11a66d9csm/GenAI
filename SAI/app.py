import streamlit as st
from groq import Groq
import os

# Page configuration
st.set_page_config(page_title="LearnSphere", page_icon="🎓", layout="wide")

# Sidebar for API Key
with st.sidebar:
    st.title("Settings")
    api_key = st.text_input("Enter your Groq API Key:", type="password")
    model = st.selectbox("Choose a Model", ["llama3-8b-8192", "llama3-70b-8192", "mixtral-8x7b-32768"])
    st.info("Get your key at [console.groq.com](https://console.groq.com/)")

# Initialize Groq Client
if api_key:
    client = Groq(api_key=api_key)
else:
    st.warning("Please enter an API key in the sidebar to start.")
    st.stop()

# Header
st.title("🎓 LearnSphere")
st.markdown("### Your Personal AI-Powered Learning Hub")
st.divider()

# Input Section
col1, col2 = st.columns([2, 1])

with col1:
    topic = st.text_input("What do you want to learn today?", placeholder="e.g., Quantum Physics, Photosynthesis, Python Lists")

with col2:
    mode = st.radio("Choose Learning Mode", ["Quick Summary", "Detailed Notes", "Quiz Me"])

# Generation Logic
if st.button("Generate Learning Content"):
    if not topic:
        st.error("Please enter a topic first!")
    else:
        with st.spinner("Processing with Groq..."):
            # Tailor the prompt based on mode
            prompts = {
                "Quick Summary": f"Explain {topic} in simple terms for a beginner. Use bullet points and a 'Key Takeaway' section.",
                "Detailed Notes": f"Provide comprehensive study notes on {topic}. Include definitions, historical context, core principles, and examples.",
                "Quiz Me": f"Generate 5 multiple-choice questions about {topic} with an answer key at the bottom."
            }

            try:
                chat_completion = client.chat.completions.create(
                    messages=[
                        {"role": "system", "content": "You are a helpful and expert educational assistant named LearnSphere."},
                        {"role": "user", "content": prompts[mode]}
                    ],
                    model=model,
                )

                response = chat_completion.choices[0].message.content

                # Output Display
                st.subheader(f"{mode}: {topic}")
                st.markdown(response)
                
                # Download Button
                st.download_button(
                    label="Download Notes as Text",
                    data=response,
                    file_name=f"{topic.replace(' ', '_')}_notes.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"An error occurred: {e}")

# Footer
st.divider()
st.caption("Powered by Groq LPU™ Technology | Built with Streamlit")
