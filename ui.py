import streamlit as st
from youtube_analyzer import build_youtube_agent

st.set_page_config(
    page_title="AI YouTube Analyzer",
    page_icon="🎥",
    layout="centered"
)

st.title("🎥 AI YouTube Video Analyzer")

@st.cache_resource
def get_agent():
    return build_youtube_agent()

agent = get_agent()

video_url = st.text_input(
    "Enter YouTube Video URL",
    placeholder="https://www.youtube.com/watch?v=..."
)

if st.button("Analyze Video"):

    if not video_url:
        st.warning("Please enter a YouTube URL.")
        st.stop()

    with st.spinner("Analyzing video..."):

        prompt = f"""
        Analyze the following YouTube video.

        Video URL:
        {video_url}

        Use the YouTube tool to retrieve all available information.

        Generate:
        1. Video Overview
        2. Complete Summary
        3. Timeline
        4. Key Points
        5. Important Concepts
        6. Final Conclusion
        """

        try:
            response = agent.run(prompt)

            st.success("Analysis Complete!")

            st.markdown(response.content)

        except Exception as e:
            st.error(f"Error: {e}")