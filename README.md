
# HireFlow AI – Intelligent Multi-Agent HR Onboarding System

HireFlow AI is an AI-powered HR onboarding automation system built using Google Agent Development Kit (ADK), NVIDIA NIM, Pinecone, PostgreSQL, and FastAPI.

The application uses specialized AI agents to support employee onboarding, HR policy retrieval, document validation, onboarding task management, and IT access request workflows.

## Features

- **Multi-Agent Architecture:** A central HR coordinator delegates requests to five specialist agents.
- **AI-Powered HR Assistant:** Uses NVIDIA NIM through Google ADK.
- **RAG-Based Policy Assistant:** Retrieves information from HR policy documents using Pinecone.
- **Employee Management:** Registers employees and retrieves employee information.
- **Document Validation:** Supports employee document completeness checks.
- **Onboarding Task Management:** Creates, retrieves, and updates employee onboarding tasks.
- **Welcome Email Drafts:** Generates welcome email drafts for HR review.
- **IT Access Management:** Creates IT access requests and retrieves their status.
- **Approval Workflow:** Records HR approval decisions and approval history.
- **Persistent Database:** Stores employee and onboarding workflow records in PostgreSQL.
- **REST API:** Exposes backend functionality through FastAPI.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Agent Framework | Google ADK |
| LLM | NVIDIA NIM |
| RAG | Pinecone |
| Backend | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database Migrations | Alembic |
| API Documentation | Swagger UI |

## Architecture

```text
                  User
                   |
          Google ADK Chat / API
                   |
             HR Coordinator
                   |
       +-----------+-----------+
       |           |           |
   Policy      Onboarding   Document
  Assistant      Agent     Validator
       |           |           |
    Pinecone   PostgreSQL  Document Tools

       +-----------+-----------+
       |                       |
  Task Management         IT Access
      Agent                 Agent
       |                       |
       +-----------+-----------+
                   |
              PostgreSQL

       FastAPI Backend
             |
       REST API Endpoints
```

## Project Structure

```text
HireFlow-AI/
│
├── backend/
│   ├── main.py
│   ├── dependencies.py
│   └── routes/
│       ├── ai_chat.py
│       ├── employees.py
│       ├── tasks.py
│       ├── emails.py
│       ├── it_access.py
│       └── approvals.py
│
├── hireflow_ai/
│   ├── agent.py
│   ├── agents/
│   ├── tools/
│   ├── config/
│   ├── database/
│   │   └── models/
│   └── rag/
│
├── migrations/
├── data/
│   ├── hr_policies/
│   └── sample_documents/
│
├── evaluation/
├── tests/
├── frontend/
├── .env.example
├── .gitignore
├── alembic.ini
└── requirements.txt
```

## Prerequisites

- Python 3.10 or later
- PostgreSQL
- NVIDIA NIM API access
- Pinecone account and API key
- Git

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Sreelakshmic222/HireFlow-AI-Intelligent-Multi-Agent-HR-Onboarding-System.git

cd HireFlow-AI-Intelligent-Multi-Agent-HR-Onboarding-System
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Create your local environment file:

```bash
cp .env.example .env
```

Update `.env` with your own NVIDIA NIM, Pinecone, and PostgreSQL credentials.

Never commit `.env` or expose API keys.

### 5. Configure PostgreSQL

Create a PostgreSQL database and user, then configure the database connection in `.env`.

The application uses these settings:

```text
DB_HOST
DB_PORT
DB_NAME
DB_USER
DB_PASSWORD
```

### 6. Apply database migrations

```bash
alembic upgrade head
```

## Running the Application

### Start the FastAPI backend

```bash
uvicorn backend.main:app --reload --port 8001
```

API documentation:

- Swagger UI: http://127.0.0.1:8001/docs
- ReDoc: http://127.0.0.1:8001/redoc

### Start the Google ADK chat interface

Open another terminal:

```bash
cd HireFlow-AI
source venv/bin/activate
adk web --port 8000
```

Open:

http://localhost:8000

## Main API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/employees/` | Register employee |
| GET | `/api/employees/` | List employees |
| GET | `/api/employees/{employee_id}` | Retrieve employee |
| GET | `/api/tasks/{employee_id}` | Retrieve onboarding tasks |
| PATCH | `/api/tasks/{employee_id}/{task_id}` | Update task status |
| POST | `/api/emails/{employee_id}` | Generate welcome email draft |
| GET | `/api/emails/{employee_id}` | Retrieve welcome email draft |
| POST | `/api/it-access/{employee_id}` | Create IT access requests |
| GET | `/api/it-access/{employee_id}` | Retrieve IT access requests |
| POST | `/api/approvals/{request_id}` | Review IT access request |
| GET | `/api/approvals/{request_id}/history` | Retrieve approval history |
| POST | `/api/chat/` | Interact with HireFlow AI |

## AI Specialist Agents

1. **Policy Assistant:** Retrieves HR policy information using Pinecone RAG.
2. **Onboarding Agent:** Handles employee registration and onboarding workflows.
3. **Document Validator:** Checks employee document completeness.
4. **Task Management Agent:** Tracks onboarding task progress.
5. **IT Access Agent:** Manages employee IT access requests and retrieves approval history.

## Current Project Status

- [x] Project setup and NVIDIA NIM integration
- [x] Pinecone-based HR policy RAG
- [x] Multi-agent architecture using Google ADK
- [x] HR onboarding automation tools
- [x] PostgreSQL database integration
- [x] SQLAlchemy models and Alembic migrations
- [x] FastAPI REST API
- [x] AI chat API integration
- [ ] React HR dashboard
- [ ] Authentication and role-based access control
- [ ] Automated testing and evaluation
- [ ] Deployment and production hardening

## Security and Limitations

This repository is a portfolio/demo project.

- IT approval uses a demonstration HR administrator allowlist; it is not production authentication.
- Email functionality currently generates drafts and does not send real emails.
- IT access approval does not perform actual infrastructure provisioning.
- Authentication, production RBAC, and deployment hardening are planned improvements.
- HR policy documents are sample project data, not official employer policies.

## Future Enhancements

- React-based HR dashboard
- Employee self-service portal
- Authentication and role-based permissions
- Automated document processing
- Workflow notifications
- Production deployment and monitoring

## Author

**Sreelakshmi C**

GitHub: [Sreelakshmic222](https://github.com/Sreelakshmic222)
