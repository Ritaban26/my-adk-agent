import os
import sys

# Make sibling packages importable
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool

# --- Import the three phase agents ---
from my_agent.agent import root_agent as trip_planner_agent
from blogpost_agent.agent import root_agent as blog_writer_agent
from wildlife_blog_qa.agent import root_agent as qa_system_agent


def load_instruction(filename: str) -> str:
    filepath = os.path.join(os.path.dirname(__file__), filename)
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


# --- Master Supervisor ---
root_agent = LlmAgent(
    name="SupervisorAgent",
    model="gemini-2.5-flash-lite",
    instruction=load_instruction("supervisor_instruction.txt"),
    description="Master supervisor that orchestrates trip planning, blog writing, and Q&A quiz across three phases.",
    tools=[
        AgentTool(trip_planner_agent),
        AgentTool(blog_writer_agent),
        AgentTool(qa_system_agent),
    ],
)
