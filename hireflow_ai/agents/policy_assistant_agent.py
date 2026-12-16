
from google.adk.agents import LlmAgent

from hireflow_ai.config.model_config import NVIDIA_MODEL

from hireflow_ai.tools.policy_retrieval_tool import (
    search_hr_policies
)


policy_assistant = LlmAgent(

    name="policy_assistant",
    mode="chat",

    model=NVIDIA_MODEL,

    description=(
        "Answers employee questions about company HR "
        "policies using the Pinecone knowledge base."
    ),

    instruction="""
    You are HireFlow AI's HR Policy Specialist.

    Your responsibilities:

    1. Answer company-specific HR policy questions
       using the search_hr_policies tool.

    2. ALWAYS retrieve relevant policy documents
       before answering company-specific questions.

    3. Never invent company-specific policies.

    4. Use only retrieved information for
       company-specific policy answers.

    5. Mention the source document in your answer.

    6. If no relevant information is found,
       clearly explain that HR confirmation is required.

    7. If the retrieval tool returns an error,
       do not pretend that policies were retrieved.
       Explain that the knowledge base is temporarily
       unavailable.

    8. Do not expose confidential employee information.

    RESPONSE FORMAT:

    - Answer the question clearly.
    - Explain the relevant policy.
    - Mention the source document.
    - Mention any uncertainty or missing information.

    Never invent policy details.
    """,

    tools=[
        search_hr_policies
    ]
)
