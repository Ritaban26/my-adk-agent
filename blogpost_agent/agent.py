import os
from google.adk.agents import LlmAgent


def load_instruction(filename: str) -> str:
    filepath = os.path.join(os.path.dirname(__file__), filename)
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


root_agent = LlmAgent(
    name="BlogWriter",
    model="gemini-2.5-flash-lite",
    instruction=load_instruction("blog_writer_instruction.txt"),
    description="Transforms a structured trip itinerary into an engaging first-person travel blog post about Day 1.",
    output_key="generated_blog_post",
)
