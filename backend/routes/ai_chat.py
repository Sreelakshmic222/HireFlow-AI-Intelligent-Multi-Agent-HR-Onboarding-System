
from typing import Optional

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from google.genai import types
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

from hireflow_ai.agent import root_agent


router = APIRouter(
    prefix="/api/chat",
    tags=["AI Assistant"],
)

APP_NAME = "hireflow_ai"

# Temporary session storage for conversational context.
session_service = InMemorySessionService()

# Connect the existing HireFlow AI root agent.
runner = Runner(
    agent=root_agent,
    app_name=APP_NAME,
    session_service=session_service,
)


class ChatRequest(BaseModel):
    user_id: str = Field(min_length=1, max_length=100)
    message: str = Field(min_length=1, max_length=5000)
    session_id: Optional[str] = None


@router.post("/")
async def chat_with_hireflow(request: ChatRequest):
    """Send a message to the HireFlow AI multi-agent system."""

    user_id = request.user_id.strip()
    message = request.message.strip()

    if not user_id or not message:
        raise HTTPException(
            status_code=400,
            detail="User ID and message cannot be empty.",
        )

    try:
        # Continue an existing session or create a new one.
        session = None

        if request.session_id:
            session = await session_service.get_session(
                app_name=APP_NAME,
                user_id=user_id,
                session_id=request.session_id,
            )

        if session is None:
            session = await session_service.create_session(
                app_name=APP_NAME,
                user_id=user_id,
            )

        # Convert the user's message into ADK content.
        new_message = types.Content(
            role="user",
            parts=[types.Part(text=message)],
        )

        response_text = ""

        # Execute the multi-agent workflow.
        async for event in runner.run_async(
            user_id=user_id,
            session_id=session.id,
            new_message=new_message,
        ):
            if event.is_final_response():
                if event.content and event.content.parts:
                    response_text = "\n".join(
                        part.text
                        for part in event.content.parts
                        if part.text
                    )

        return {
            "status": "success",
            "application": "HireFlow AI",
            "user_id": user_id,
            "session_id": session.id,
            "message": message,
            "response": response_text,
        }

    except Exception as error:
        print(f"HireFlow AI chat error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Unable to process the AI request. Check backend logs.",
        )
