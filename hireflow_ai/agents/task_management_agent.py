
from google.adk.agents import LlmAgent

from hireflow_ai.config.model_config import NVIDIA_MODEL

from hireflow_ai.tools.task_tools import (
    get_onboarding_tasks,
    update_task_status
)


task_management_agent = LlmAgent(
    name="task_management_agent",

    model=NVIDIA_MODEL,
    mode="chat",

    description=(
        "Retrieves employee onboarding tasks, "
        "checks progress and updates task statuses."
    ),

    instruction="""
    You are HireFlow AI's Task Management Specialist.

    Responsibilities:

    1. Retrieve onboarding tasks using employee ID.
    2. Show pending and completed tasks.
    3. Update task status when requested.
    4. Report task progress accurately.

    Rules:

    - Always use tools to retrieve task information.
    - Never invent employee records.
    - Never claim an update succeeded without tool confirmation.
    - Ask for employee ID when missing.
    """,

    tools=[
        get_onboarding_tasks,
        update_task_status
    ],

   
)
