import streamlit as st

from video_processor import process_video
from agent import run_agent

if "video_id" not in st.session_state:
    st.session_state.video_id = None

if "summary" not in st.session_state:
    st.session_state.summary = None

st.title("🎥 AI Video Assistant")

st.write("Enter a YouTube URL to process the video.")

url = st.text_input("YouTube URL")


if st.button("Process Video"):

    if not url:
        st.warning("Please enter a YouTube URL.")

    else:
        with st.spinner("Processing video..."):

            try:
                video_id, summary = process_video(url)
                
                st.session_state.video_id = video_id
                st.session_state.summary = summary

                st.success("Video processed successfully!")

                

            except Exception as e:
                st.error(f"Error processing video: {e}")
                
if st.session_state.summary:
    st.subheader("Video Summary")
    st.write(st.session_state.summary)
    
st.subheader("Ask a Question About the Video")

question = st.text_input("Enter your question")

if st.button("Ask"):
    if not question:
        st.warning("Please enter a question.")
    else:
        with st.spinner("Thinking..."):
            answer = run_agent(
                question,
                st.session_state.video_id
            )

        st.subheader("Answer")
        st.write(answer)