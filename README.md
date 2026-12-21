# Women Oncology Support & Awareness Chatbot

An AI-powered, privacy-first, non-diagnostic conversational web app designed to provide **early awareness, symptom guidance, preventive screening recommendations, and curated public-health education** for women's cancers:

- **Breast Cancer**
- **Cervical Cancer**
- **Ovarian Cancer**
- **Uterine / Endometrial Cancer**

> **Medical Disclaimer:** This application provides health awareness and education only. It does **not** diagnose diseases, rule out cancer, or replace consultation with a qualified healthcare professional.

---

## Architecture

- **Frontend (`static/`)**: Empathetic, responsive web chat UI with a 5-step guided awareness check, quick-reply chips, live Low/Moderate/High awareness signal card, trusted resource links, and one-click session erasure.
- **Backend (`app/main.py`, `app/conversation.py`)**: FastAPI REST service with privacy-first **in-memory-only** sessions (auto-expiring TTL, zero disk persistence).
- **AI Conversational Layer (`app/gemini_service.py`)**: Powered by the official `google-genai` Interactions API (`gemini-4-hydrogen`, `store=False` for privacy, optional Google Search grounding) with an automatic **Local Demo Mode** fallback when `GEMINI_API_KEY` is not set.
- **Symptom Awareness & Rules Engine (`app/risk_engine.py`)**: Deterministic evaluation of age, family history, menstrual/reproductive history, lifestyle factors, and symptoms into Low / Moderate / High awareness guidance tiers.
- **Curated Knowledge Base (`app/knowledge_base.py`)**: Public-health awareness summaries and vetted links from WHO, NHS, CDC, and the American Cancer Society.
- **Safety Guardrails (`app/guardrails.py`)**: Strict non-diagnostic system prompt, output sanitizer, and acute emergency escalation.

---

## Quick Start (Local)

1. **Create a virtual environment and install dependencies:**

   ```bash
   cd /Users/anacukic/.gemini/antigravity/scratch/women-oncology-chatbot
   uv venv --python 3.12
   source .venv/bin/activate
   uv pip install -r requirements.txt
   ```

2. **Configure environment (optional for Demo Mode, required for live Gemini):**

   ```bash
   cp .env.example .env
   # Add your GEMINI_API_KEY in .env (optional: set ENABLE_GOOGLE_SEARCH=true)
   ```

3. **Run the server:**

   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

   Open [http://localhost:8000](http://localhost:8000) in your browser.

4. **Run automated guardrail & API tests:**

   ```bash
   pytest -v
   ```

---

## Run with Docker

```bash
cp .env.example .env
docker compose up --build
```
