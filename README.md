# BriefReady

### From Unclear Client Requests to Structured Project Briefs

BriefReady is an AI-powered requirements analysis platform that transforms unstructured client requests into structured, evidence-backed and editable project briefs.

**Live Application:** [Open BriefReady](https://o-n-lime.vercel.app/)

**Backend API:** [Render Backend](https://o-n.onrender.com)

**API Documentation:** [Explore API Docs](https://o-n.onrender.com/docs)

![React and Vite](https://img.shields.io/badge/Frontend-React%20%2B%20Vite-blue)
![FastAPI](https://img.shields.io/badge/Backend-FastAPI-green)
![Python](https://img.shields.io/badge/Language-Python-yellow)
![Google Gemini](https://img.shields.io/badge/AI-Google%20Gemini-blue)
![Deployment](https://img.shields.io/badge/Deployment-Vercel%20%2B%20Render-black)

---

## 1. Overview

Client requirements are often incomplete, vague or scattered across informal conversations. Missing information and contradictory instructions can lead to misunderstandings during project development.

**BriefReady helps convert these requests into clear, actionable project briefs.**

The platform focuses on:

- Identifying confirmed and unclear requirements.
- Detecting missing information and ambiguities.
- Finding contradictions and potential project risks.
- Generating relevant client clarification questions.
- Organizing deliverables and acceptance criteria.
- Producing an editable, structured project brief.

**Core principle:** AI should clarify client requirements, not silently invent them.

## 2. Try the Live Application

The application is deployed and accessible through the following links:

| Component | Platform | Link |
|---|---|---|
| Frontend | Vercel | [Open Application](https://o-n-lime.vercel.app/) |
| Backend | Render | [Backend API](https://o-n.onrender.com) |
| API Documentation | Render | [Swagger UI](https://o-n.onrender.com/docs) |

### How to Evaluate BriefReady

No local installation or API key configuration is required to try the deployed application.

1. Open the [BriefReady application](https://o-n-lime.vercel.app/).
2. Enter a client project request in the input section, or try one of the available example requests.
3. Submit the request for analysis.
4. Review the generated analysis, including confirmed requirements, unclear information, missing details and potential risks.
5. Explore the clarification questions generated for the client.
6. Review and edit the generated project brief.

**Suggested test input:**

> Build an online bookstore where users can browse books, create accounts, purchase books and track their orders. The website should support online payments and an admin dashboard for managing inventory. It should be mobile-friendly and launch as soon as possible.

Try modifying the request with incomplete information or contradictory instructions to explore how BriefReady identifies ambiguity and potential risks.

**Note:** Render's free-tier services may take some time to wake up after a period of inactivity. If the first request takes longer than expected, allow the backend to start and retry.

---

## 3. System Architecture

BriefReady consists of three main layers:

- **Frontend:** React application for submitting requests and reviewing generated briefs.
- **Backend:** FastAPI service for request validation, API handling and orchestration.
- **AI Engine:** Python-based processing pipeline combining Gemini extraction with deterministic analysis.

### Architecture Flow

```mermaid
flowchart TD
    A["User"] --> B["React + Vite Frontend"]
    B -->|"POST /api/v1/briefs/analyze"| C["FastAPI Backend"]
    C --> D["BriefReady AI Engine"]
    D <--> E["Google Gemini API"]
    D --> F["Evidence Verification"]
    F --> G["Deterministic Analysis"]
    G --> H["Risk & Contradiction Analysis"]
    H --> I["Brief Generation"]
    I --> J["Structured JSON Response"]
    J --> B
```

### Deployment Architecture

```mermaid
flowchart LR
    A["User / Browser"] --> B["Vercel"]
    B -->|"API Requests"| C["Render"]
    C --> D["AI Engine"]
    D <--> E["Google Gemini API"]
    C -->|"Analysis Response"| B
    B --> A
```

---

## 4. AI Processing Pipeline

The AI engine combines LLM-based extraction with deterministic Python processing.

| Stage | Responsibility |
|---|---|
| Requirement Extraction | Extract structured information from client requests using Gemini. |
| Evidence Verification | Check extracted evidence against the original request. |
| Deterministic Analysis | Detect vague wording and missing clarification questions. |
| Risk Analysis | Identify contradictions, merge related questions and prioritize findings. |
| Brief Generation | Generate the structured brief using verified information. |

### Evidence Verification

A key part of BriefReady is its evidence-validation mechanism.

The engine supports:

- Exact and normalized evidence matching.
- Detection of unsupported evidence.
- Evidence position tracking.
- Separation of unverified requirements from confirmed requirements.

Unsupported requirements are not silently treated as confirmed facts.

**Important:** Evidence verification checks whether quoted text exists in the original request. It does not guarantee that the interpretation of that text is correct. Human review remains important.

### Deterministic Analysis

Python-based processing additionally handles:

- Vague wording detection.
- Missing clarification questions.
- Question deduplication.
- Reference and identifier integrity.
- Acceptance-criteria coverage warnings.
- Contradiction and risk prioritization.

---

## 5. Implemented Features

| Component | Functionality |
|---|---|
| Request Input | Submit project requests through the frontend. |
| File Input | Upload supported `.txt` and `.md` files. |
| AI Integration | Gemini-based requirement extraction. |
| Validation | Schema and evidence verification. |
| Requirement Analysis | Identify vague and incomplete requirements. |
| Risk Analysis | Identify contradictions and potential conflicts. |
| Clarification Questions | Generate and prioritize missing-information questions. |
| Brief Generation | Assemble structured briefs from verified content. |
| Backend API | FastAPI analysis endpoint. |
| Review Workspace | Review and edit generated project information. |
| Example Requests | Explore the application using predefined examples. |
| Testing | AI engine tests and evaluation suite. |

---

## 6. Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React, Vite |
| Styling | Tailwind CSS |
| Backend | Python, FastAPI |
| AI Engine | Python |
| AI Provider | Google Gemini API |
| Validation | Pydantic |
| API Server | Uvicorn |
| Testing | Pytest |
| Version Control | Git, GitHub |
| Frontend Deployment | Vercel |
| Backend Deployment | Render |

---

## 7. Project Structure

```text
O-n-/
│
├── frontend/              # React frontend
│
├── backend/               # FastAPI application
│   ├── app/
│   │   ├── __init__.py
│   │   └── main.py
│   └── requirements.txt
│
├── ai_engine/             # AI processing engine
│   ├── backend/
│   │   ├── ai_engine.py
│   │   ├── analyzer.py
│   │   ├── brief_generator.py
│   │   ├── config.py
│   │   ├── errors.py
│   │   ├── llm_client.py
│   │   ├── prompts.py
│   │   ├── risk_analyzer.py
│   │   ├── schemas.py
│   │   └── validator.py
│   │
│   ├── tests/
│   ├── evaluation/
│   └── requirements.txt
│
└── README.md
```

---

## 8. API Reference

### Analyze Project Request

**Endpoint:** `POST /api/v1/briefs/analyze`

**Request:**

```json
{
  "project_request": "Build an online bookstore with user authentication, payments and order tracking."
}
```

The FastAPI backend validates the request and passes it to the AI engine for processing.

### Available Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Backend welcome response |
| GET | `/health` | Health check |
| POST | `/api/v1/briefs/analyze` | Analyze a project request |

For interactive API testing, visit:

`YOUR_RENDER_BACKEND_URL/docs`

---

## 9. Running Locally (Optional)

The live application can be evaluated without local setup. Developers who want to explore or modify the source code can run the project locally.

### Prerequisites

- Python 3.11 or compatible version.
- Node.js and npm.
- Google Gemini API key.
- Git.

### Step 1: Clone the repository

```bash
git clone https://github.com/pankajsoni1661-stack/O-n-.git
cd O-n-
```

### Step 2: Configure the AI engine

Create `ai_engine/.env`:

```env
LLM_PROVIDER=gemini
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=your_model_name
```

Keep your API key private and never commit the `.env` file.

### Step 3: Install backend dependencies

Create a virtual environment:

```bash
python -m venv backend/venv
```

Activate it on Windows PowerShell:

```powershell
.\backend\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r backend/requirements.txt
pip install -r ai_engine/requirements.txt
```

### Step 4: Run the backend

```powershell
cd backend
python -m uvicorn app.main:app --reload
```

Backend:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### Step 5: Run the frontend

Open another terminal:

```bash
cd frontend
npm install
```

Create `frontend/.env`:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000/api/v1/briefs
```

Start the development server:

```bash
npm run dev
```

Open:

`http://localhost:5173`

---

## 10. Testing and Evaluation

BriefReady includes a test suite and an evaluation framework designed to assess the reliability of its AI processing pipeline.

The evaluation covers different types of client requests, including:

- Very vague requests.
- Highly detailed requests.
- Requests with missing deadlines.
- Incomplete requirements.
- Ambiguous instructions.
- Contradictory information.

Run the evaluation suite:

```bash
cd ai_engine
python -m evaluation.run_eval --delay 6
```

The evaluation suite was successfully executed with **96 passing checks** in the development environment.

The tests focus on requirement extraction, validation, evidence integrity, ambiguity handling and analysis reliability.

---

## 11. Current Limitations

- Project analysis is currently held in browser memory and is not persisted across refreshes or sessions.
- User authentication and persistent project history are not implemented.
- Evidence matching does not guarantee semantic correctness, so human review remains necessary.
- AI-generated analysis depends on the availability and response of the configured Gemini API.
- Backend availability on the free hosting tier may involve a startup delay after inactivity.

---

## 12. Future Improvements

Potential areas of further development include:

- Persistent project storage and user authentication.
- Project history and comparison between different brief versions.
- Improved semantic verification of extracted requirements.
- More advanced dependency and feasibility analysis.
- Collaborative review between clients and development teams.
- Exporting project briefs into PDF and other formats.

---

## BriefReady

**From unclear requirements to clear, structured and actionable project briefs.**

Built with React, FastAPI, Python and Google Gemini.

Frontend deployed on Vercel | Backend deployed on Render.
