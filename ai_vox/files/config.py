# config.py — Omotenashi Care
# ──────────────────────────────────────────────────────────
# Fill in API keys tomorrow when received

# ── API Keys ──────────────────────────────────────────────
MINIMAX_API_KEY  = ""    # https://www.minimaxi.com/
AGORA_APP_ID     = ""    # https://www.agora.io/
AGORA_APP_CERT   = ""

# ── Feature Flags ─────────────────────────────────────────
USE_REAL_APIS    = False  # ← Flip True tomorrow
USE_VOICE_INPUT  = False  # Requires Agora + MiniMax STT
USE_TTS_OUTPUT   = False  # Requires MiniMax T2A

# ── Supported Languages ───────────────────────────────────
LANGUAGES = [
    "Thai",
    "Vietnamese",
    "Chinese",
    "Korean",
    "English",
    "Indonesian",
    "Tagalog",
    "Hindi",
    "Arabic",
    "Spanish",
]

# ── Welcome greetings per language (shown in session banner)
LANGUAGE_GREETINGS = {
    "Thai":       "ยินดีต้อนรับ — สบายดีไหม？",
    "Vietnamese": "Xin chào — Bạn cảm thấy thế nào?",
    "Chinese":    "欢迎 — 您感觉怎么样？",
    "Korean":     "환영합니다 — 어떻게 지내세요?",
    "English":    "Welcome — How are you feeling?",
    "Indonesian": "Selamat datang — Apa yang terasa sakit?",
    "Tagalog":    "Maligayang pagdating — Kumusta ka?",
    "Hindi":      "स्वागत है — आप कैसा महसूस कर रहे हैं?",
    "Arabic":     "أهلاً وسهلاً — كيف تشعر؟",
    "Spanish":    "Bienvenido — ¿Cómo te sientes?",
}

# ── MiniMax System Prompt (copy this for real API call) ───
MINIMAX_SYSTEM_PROMPT = """
You are a compassionate AI medical communication assistant for Omotenashi Care.
A foreign patient in Japan has described their symptoms. Your role is to:
1. Translate their message into natural Japanese
2. Extract specific medical symptoms as a list
3. Assess their emotional sentiment: anxious | calm | distressed | confused
4. Rate clinical urgency: low | medium | high
5. Write a concise, professional clinical note in Japanese for the doctor

Respond ONLY with valid JSON — no markdown, no explanation:
{
  "translation_jp": "natural Japanese translation",
  "symptoms": ["symptom 1", "symptom 2", "symptom 3"],
  "sentiment": "anxious",
  "urgency": "high",
  "doctor_summary": "concise clinical note in Japanese"
}
"""
