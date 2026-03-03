# ⛩️ Omotenashi Care — おもてなしケア

> AI-powered medical communication bridge for foreign patients in Japan.
> No patient left behind. No feeling lost in translation.

**Hackathon Track:** ⛩️ Omotenashi AI
**Stack:** TRAE · MiniMax · Agora

---

## 🚀 Run Now (Mock Mode — no API keys needed)

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open in browser → two tabs side by side simulates patient + doctor view.

---

## 🔌 Tomorrow: Connect Real APIs (30 min)

### Step 1 — Add keys to config.py
```python
MINIMAX_API_KEY = "your_key_here"
AGORA_APP_ID    = "your_key_here"
AGORA_APP_CERT  = "your_cert_here"
USE_REAL_APIS   = True
```

### Step 2 — Replace mock functions in mock_api.py
Each mock function has the real API call in a comment block directly below it.
Just uncomment and delete the mock return.

### Step 3 — Enable voice (Phase 2)
```python
USE_VOICE_INPUT = True   # Agora mic capture → MiniMax STT
USE_TTS_OUTPUT  = True   # MiniMax T2A speaks doctor response
```

---

## 🎯 Demo Script

| Step | Action | What judge sees |
|------|--------|-----------------|
| 1 | Click Start Session, select Thai | Live session banner |
| 2 | Type Thai symptoms (chest/stairs/dizzy) | Transcript box |
| 3 | Click Send to Doctor | Doctor panel fills instantly |
| 4 | Show doctor panel | HIGH urgency + Japanese clinical note |
| 5 | Doctor types ECG recommendation | — |
| 6 | Click Send & Translate | Patient sees Thai response |

**Total: 60 seconds.**

---

## 🏗️ Architecture

```
[Patient] speaks Thai
     │
     ▼
[Agora] audio stream ──────────────────────────────► [Doctor]
     │                                                    ▲
     ▼                                                    │
[MiniMax STT] → text                                      │
     │                                          [MiniMax TTS]
     ▼                                                    ▲
[MiniMax LLM]                                             │
  • translate → JP                              [MiniMax LLM]
  • extract symptoms                             translate back
  • detect sentiment                                       ▲
  • rate urgency                                           │
  • write clinical note                         Doctor types response
     │
     ▼
[Doctor Summary Card]
  • JP translation
  • Symptom pills
  • Sentiment + Urgency tags
  • Clinical note
```

---

## 📁 Files

| File | Purpose |
|------|---------|
| `app.py` | Main Streamlit UI |
| `mock_api.py` | Mock responses + real API stubs |
| `config.py` | Keys, flags, language data, MiniMax prompt |
| `TRAE_PROMPT.txt` | Full prompt to regenerate app in TRAE |
| `requirements.txt` | Dependencies |
