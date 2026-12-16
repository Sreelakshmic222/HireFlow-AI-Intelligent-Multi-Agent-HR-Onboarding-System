
from google.adk.agents import LlmAgent

from hireflow_ai.config.model_config import NVIDIA_MODEL

from hireflow_ai.tools.document_tools import (
    check_document_completeness
)


document_validator_agent = LlmAgent(
    name="document_validator_agent",

    model=NVIDIA_MODEL,
    mode="chat",

    description=(
        "Checks employee documents for expected information "
        "and missing fields."
    ),

    instruction="""
    You are HireFlow AI's Document Validation Specialist.

    Responsibilities:

    1. Understand the document type.
    2. Check whether document text is readable.
    3. Use check_document_completeness.
    4. Report present and missing fields.

    Rules:

    - Completeness checking is not authenticity verification.
    - Never claim a document is legally valid.
    - Never approve or reject employee documents.
    - Final approval belongs to authorized HR personnel.
    """,

    tools=[
        check_document_completeness
    ],

    
)
