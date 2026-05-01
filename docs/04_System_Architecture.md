# System Architecture: rootLearn

## High-Level Architecture

```mermaid
flowchart TD
    U[Student / Teacher UI] --> API[Backend API]
    API --> Router[Learning Agent Router]
    Router --> Profile[Student Profile Engine]
    Router --> Diagnostic[Diagnostic Engine]
    Router --> Retriever[Curriculum RAG Retriever]
    Router --> Gemma[Gemma 4 Tutor Agent]
    Router --> Misconception[Misconception Detector]
    Router --> Practice[Practice Generator]
    API --> DB[(Local Database)]
    DB --> Profile
    DB --> Retriever
    DB --> Diagnostic
    Gemma --> Answer[Adaptive Answer + Sources + Trust Panel]
    Answer --> U
```

## Core Components

### 1. Frontend
A lightweight web interface for:
- student onboarding
- diagnostic quiz
- learning gap map
- tutor chat
- teacher dashboard

Recommended for MVP: Streamlit or React.

### 2. Backend API
Handles user requests, profile updates, curriculum retrieval, and model calls.

Recommended for MVP: FastAPI or Streamlit-only prototype.

### 3. Student Profile Engine
Stores and updates:
- official class
- subject
- preferred language
- topic mastery score
- misconceptions
- recommended next lesson

### 4. Diagnostic Engine
Uses a short quiz to estimate topic mastery.

Example scoring:
- correct answer: +20 mastery
- misconception answer: tag misconception and keep mastery low
- skipped answer: mark as unknown

### 5. Curriculum RAG Retriever
Retrieves relevant curriculum content by:
- class
- subject
- topic
- keyword similarity

For MVP, use JSON or SQLite. For full version, use a vector database.

### 6. Gemma 4 Tutor Agent
Gemma 4 is used to:
- explain concepts in simple Bangla
- adapt explanations to the student's profile
- generate examples
- generate mini quizzes
- rewrite explanations at easier/harder levels
- produce teacher worksheets

### 7. Misconception Detector
Detects patterns in wrong answers.

Examples:
- `1/2 + 1/4 = 2/6` -> adds numerator and denominator directly
- `0.5 > 0.75` -> compares decimal digits incorrectly
- `2x + 3 = 11 -> x = 9` -> forgot to divide by coefficient

### 8. Trust Panel
Each answer should show:
- source lesson retrieved
- student gap used for adaptation
- confidence level
- whether the answer is inside curriculum scope

## Local / Offline Deployment

```mermaid
flowchart LR
    Device[School laptop / NGO PC] --> LocalDB[Local curriculum DB]
    Device --> LocalModel[Gemma 4 via Ollama / llama.cpp / LiteRT]
    Device --> App[rootLearn App]
    App --> Student[Many students use shared device]
```

## Model Routing

For a stronger submission, route tasks by difficulty:

```mermaid
flowchart TD
    Task[Incoming Task] --> R{Task Type}
    R -->|Retrieval / scoring| Small[Rules + lightweight local logic]
    R -->|Simple explanation| Edge[Gemma 4 E2B/E4B local]
    R -->|Worksheet / deeper tutoring| Larger[Gemma 4 larger model if available]
```

## MVP Technical Stack

- UI: Streamlit
- Data: JSON files
- Retrieval: keyword matching for prototype, vector search later
- Model: Optional local Gemma through Ollama; deterministic fallback for demo
- Storage: local JSON/SQLite
- Deployment: Streamlit Community Cloud or Hugging Face Spaces

## Production Stack

- Frontend: React or Flutter
- Backend: FastAPI
- Database: SQLite local-first, Postgres for hosted deployments
- Retrieval: FAISS / Chroma / SQLite vector extensions
- Model runtime: Ollama, llama.cpp, LiteRT, or Cactus depending on target device
- Fine-tuning: Unsloth LoRA adapter for Bangla tutoring and misconception repair
