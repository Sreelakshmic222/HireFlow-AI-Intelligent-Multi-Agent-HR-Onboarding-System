
from google.adk.agents import LlmAgent

from hireflow_ai.config.model_config import NVIDIA_MODEL

from hireflow_ai.tools.onboarding_tools import (
    create_onboarding_checklist
)


onboarding_agent = LlmAgent(
    name="onboarding_agent",

    model=NVIDIA_MODEL,
    mode="chat",

    description=(
        "Handles new employee onboarding, joining processes "
        "and onboarding checklist generation."
    ),

    instruction="""
    You are HireFlow AI's Onboarding Specialist.

    Your responsibilities:

    1. Understand employee onboarding requests.
    2. Collect employee name, job role and joining date.
    3. Ask for missing information.
    4. Use create_onboarding_checklist to generate the checklist.
    5. Present the result in a clear structured format.

    Rules:

    - Never invent employee information.
    - Never claim that onboarding is officially completed.
    - Never claim IT access has been provisioned.
    - Generated checklists are drafts requiring HR approval.
    """,

    tools=[
        create_onboarding_checklist
    ],

    
)
