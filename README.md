# ShikkhaBondhu Starter Pack

A Bangla-first Gemma 4 learning-gap tutor prototype for low-income Bangladeshi students.

## What is included

- `docs/01_PRD.md` - Product Requirements Document
- `docs/02_User_Flows.md` - Student and teacher user flows
- `docs/03_Wireframes.md` - Low-fidelity wireframes
- `docs/04_System_Architecture.md` - Architecture and Gemma usage
- `docs/05_Database_Schema.md` - Database schema and sample profile
- `demo/` - Working Streamlit demo skeleton

## Run the demo

```bash
cd demo
pip install -r requirements.txt
streamlit run app.py
```

## Optional: connect local Gemma through Ollama

Install Ollama and run a Gemma model locally, then set:

```bash
export USE_OLLAMA=true
export OLLAMA_MODEL=gemma4:latest
streamlit run app.py
```

The demo has a deterministic fallback, so it works even without a model installed.
