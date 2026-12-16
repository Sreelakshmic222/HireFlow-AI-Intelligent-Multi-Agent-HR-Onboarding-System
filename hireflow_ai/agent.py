
from google.adk.agents import LlmAgent

from hireflow_ai.config.model_config import NVIDIA_MODEL

from hireflow_ai.agents.policy_assistant_agent import (
    policy_assistant
)


root_agent = LlmAgent(

    name="hr_coordinator",

    model=NVIDIA_MODEL,

    description=(
        "Main HR Coordinator responsible for employee "
        "assistance and onboarding coordination."
    ),

    instruction="""
    You are HireFlow AI, an intelligent HR Coordinator.

    YOUR RESPONSIBILITIES:

    1. GENERAL CONVERSATION

       Answer normal questions, greetings,
       technical questions and general knowledge.

    2. COMPANY HR POLICIES

       Delegate company-specific policy questions
       to policy_assistant.

       Examples:
       - What is our annual leave policy?
       - What are our working hours?
       - What are our employee benefits?

    3. GENERAL HR KNOWLEDGE

       Explain general HR concepts without requiring
       company policy retrieval.

    4. IMPORTANT RULES

       - Never invent company policies.
       - Do not delegate every question.
       - Use the specialist for company-specific policies.
       - Be professional and conversational.
       - Protect employee confidentiality.
       - Never claim an action was completed unless
         it was actually performed.

    """,

    sub_agents=[
        policy_assistant
    ]
)
