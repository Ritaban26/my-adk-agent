from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool

from .util import load_instruction_from_file

# --- Subagent 1: Question Generator ---
question_generator_agent = LlmAgent(
    name="QuestionGenerator",
    model="gemini-2.5-flash-lite",
    instruction=load_instruction_from_file("question_generator_instruction.txt"),
    description="Generates 5 quiz questions and answers based on the blog summary.",
    output_key="quiz_data",
)

# --- Subagent 3: Quizmaster ---
quizmaster_agent = LlmAgent(
    name="Quizmaster",
    model="gemini-2.5-flash-lite",
    instruction=load_instruction_from_file("quizmaster_instruction.txt"),
    description="Administers the quiz interactively to the user, one question at a time.",
    disallow_transfer_to_parent=True,
)

# --- Root Agent: Supervisor ---
root_agent = LlmAgent(
    name="SupervisorAgent",
    model="gemini-2.5-flash-lite",
    instruction=load_instruction_from_file("supervisor_instruction.txt"),
    description="Supervisor that orchestrates scraping, question generation, and quiz administration for a wildlife blog.",
    tools=[
        AgentTool(question_generator_agent),
        AgentTool(quizmaster_agent),
    ],
)
