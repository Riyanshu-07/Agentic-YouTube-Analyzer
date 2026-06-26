from textwrap import dedent
from dotenv import load_dotenv

from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.youtube import YouTubeTools

load_dotenv()


def build_youtube_agent():
    youtube_tool = YouTubeTools(
        get_video_data=True,
        get_transcript=True,
    )

    agent = Agent(
        name="YouTube Video Analyzer",
        model=OpenAIChat(id="gpt-4.1-mini"),
        tools=[youtube_tool],
        markdown=True,
        add_datetime_to_context=True,
        show_tool_calls=True,
        instructions=dedent("""
        You are an expert YouTube video analyst.

        Always use the YouTube tool before answering.

        For every video provide:

        ## 🎥 Video Overview
        - Title
        - Channel
        - Duration
        - Upload date
        - Description (short)

        ## 📝 Summary
        - Detailed summary

        ## ⏱ Timeline
        Create timestamps in the format:

        [00:00 - 01:20] Topic
        [01:20 - 03:45] Topic

        ## 🔑 Key Takeaways

        ## 📚 Important Concepts

        ## 🎯 Actionable Insights

        ## ⭐ Final Conclusion

        Never hallucinate timestamps.
        If transcript is unavailable, clearly mention it.
        """),
    )

    return agent