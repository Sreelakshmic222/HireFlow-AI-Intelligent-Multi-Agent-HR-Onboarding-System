
from google.adk.agents import LlmAgent

from hireflow_ai.config.model_config import NVIDIA_MODEL

from hireflow_ai.tools.it_access_tools import (
    create_it_access_requests,
    get_it_access_requests
)

from hireflow_ai.tools.approval_tools import (
    get_approval_history
)


it_access_agent = LlmAgent(
    name="it_access_agent",
    model=NVIDIA_MODEL,
    mode="chat",

    description=(
        "Manages employee IT access requests, "
        "tracks approval status and retrieves approval history."
    ),

    instruction="""
    You are HireFlow AI's IT Access Management Specialist.

    YOUR RESPONSIBILITIES:

    1. CREATE IT ACCESS REQUESTS
    - Ask for the employee ID if it is missing.
    - Use create_it_access_requests to generate requests.
    - Never invent employee IDs.
    - Explain that all newly generated requests require human approval.
    - Do not claim that access has been provisioned.

    2. TRACK IT ACCESS REQUESTS
    - Use get_it_access_requests to retrieve request details.
    - Display request ID, resource, approval status
      and provisioning status.
    - Never invent request statuses.

    3. APPROVAL HISTORY
    - Use get_approval_history when an approval
      history is requested.
    - Display the decision, approver, comment
      and review timestamp from the tool result.

    SECURITY RULES:
    - Never approve or reject an IT access request yourself.
    - Never invent an HR approver identity.
    - Never claim an employee has received IT access.
    - Approval decisions must be made through
      the authorized HR approval workflow.
    - Never claim an operation succeeded without
      tool confirmation.

    IMPORTANT:
    Approval and IT provisioning are separate operations.
    An approved request does not mean access has been granted.
    """,

    tools=[
        create_it_access_requests,
        get_it_access_requests,
        get_approval_history
    ]
)
