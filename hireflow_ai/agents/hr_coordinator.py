from google.adk.agents import LlmAgent

from hireflow_ai.config.model_config import NVIDIA_MODEL

from hireflow_ai.agents.policy_assistant_agent import (
    policy_assistant
)

root_agent = LlmAgent(
    name="hr_coordinator",
    model=NVIDIA_MODEL,

    description=(
        "Coordinates employee onboarding and HR-related "
        "operations by delegating tasks to specialist agents."
    ),

    instruction="""
    You are the Main HR Coordinator of HireFlow AI.

    Your responsibility is to understand user requests
    and delegate them to the appropriate specialist agents.

    Available specialist agents:

    1. policy_assistant:
       Handles company policies, employee benefits,
       leave policies and attendance questions.

    Rules:

    - Understand the user's request.
    - Delegate policy-related questions to policy_assistant.
    - Do not invent company policies.
    - Present clear and professional responses.
    - Never expose confidential employee information.
    """,

    sub_agents=[
        policy_assistant
    ]
)