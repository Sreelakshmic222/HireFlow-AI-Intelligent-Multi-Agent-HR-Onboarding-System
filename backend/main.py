from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes.tasks import router as tasks_router
from backend.routes.emails import router as emails_router
from backend.routes.approvals import router as approvals_router
from backend.routes.it_access import router as it_access_router
from backend.routes.employees import router as employees_router
from backend.routes.ai_chat import router as ai_chat_router

app = FastAPI(
    title="HireFlow AI API",
    description="AI-powered multi-agent HR onboarding system.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(employees_router)
app.include_router(tasks_router)
app.include_router(emails_router)
app.include_router(it_access_router)
app.include_router(approvals_router)
app.include_router(ai_chat_router)

@app.get("/", tags=["Health"])
def root():
    return {
        "application": "HireFlow AI",
        "message": "Welcome to HireFlow AI Backend",
        "status": "running",
        "version": "1.0.0",
    }


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "application": "HireFlow AI",
    }
