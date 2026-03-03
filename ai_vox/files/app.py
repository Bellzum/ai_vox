import streamlit as st
import time
from mock_api import mock_analyze_symptoms, mock_doctor_response_translate, mock_tts_response
from config import LANGUAGES, LANGUAGE_GREETINGS

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Omotenashi Care | おもてなしケア",
    page_icon="⛩️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ─── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@300;400;600&family=Noto+Sans+JP:wght@300;400;500&display=swap');

:root {
    --ink:        #1A1208;
    --parchment:  #F9F5EE;
    --washi:      #EDE8DE;
    --torii:      #C0392B;
    --torii-soft: #FAEAEA;
    --matcha:     #4A7C59;
    --matcha-soft:#EBF3ED;
    --gold:       #B8860B;
    --gold-soft:  #FDF6E3;
    --indigo:     #2C3E7A;
    --indigo-soft:#EEF0FA;
    --border:     #DDD8CE;
    --shadow:     0 4px 24px rgba(26,18,8,0.08);
}

* { font-family: 'Noto Sans JP', sans-serif; }
h1, h2, h3 { font-family: 'Noto Serif JP', serif; }

.stApp { background-color: var(--parchment); }
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 1.5rem; padding-bottom: 2rem; max-width: 1280px; }

/* ── Header ── */
.app-header {
    text-align: center;
    padding: 1.8rem 0 1.5rem;
    border-bottom: 2px solid var(--border);
    margin-bottom: 2rem;
    position: relative;
}
.app-header::before {
    content: "⛩";
    font-size: 1.5rem;
    display: block;
    margin-bottom: 0.5rem;
    opacity: 0.6;
}
.app-title {
    font-family: 'Noto Serif JP', serif;
    font-size: 2.4rem;
    color: var(--ink);
    letter-spacing: 2px;
    margin: 0;
    font-weight: 600;
}
.app-title span { color: var(--torii); }
.app-subtitle {
    font-size: 0.85rem;
    color: #888;
    margin-top: 0.4rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    font-weight: 300;
}

/* ── Panel Cards ── */
.panel-card {
    background: white;
    border: 1.5px solid var(--border);
    border-radius: 16px;
    padding: 1.8rem;
    box-shadow: var(--shadow);
}

.role-badge {
    display: inline-block;
    padding: 4px 14px;
    border-radius: 20px;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 1.2px;
    text-transform: uppercase;
    margin-bottom: 1rem;
}
.badge-patient { background: var(--matcha-soft); color: var(--matcha); }
.badge-doctor  { background: var(--indigo-soft); color: var(--indigo); }

.panel-title {
    font-family: 'Noto Serif JP', serif;
    font-size: 1.3rem;
    color: var(--ink);
    margin-bottom: 0.2rem;
}
.panel-sub { font-size: 0.82rem; color: #999; margin-bottom: 1.2rem; }

/* ── Session Banner ── */
.session-banner {
    background: linear-gradient(135deg, var(--matcha-soft), var(--gold-soft));
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 0.8rem 1.2rem;
    text-align: center;
    font-size: 0.88rem;
    color: var(--ink);
    font-weight: 500;
    margin-bottom: 1.5rem;
}
.live-dot {
    display: inline-block;
    width: 8px; height: 8px;
    background: #22C55E;
    border-radius: 50%;
    margin-right: 6px;
    animation: pulse 2s infinite;
}
@keyframes pulse { 0%,100%{opacity:1} 50%{opacity:0.3} }

/* ── Transcript ── */
.transcript-box {
    background: var(--washi);
    border-left: 3px solid var(--matcha);
    border-radius: 0 8px 8px 0;
    padding: 1rem 1.2rem;
    font-size: 0.93rem;
    color: var(--ink);
    line-height: 1.8;
    margin: 0.5rem 0 1rem;
    font-style: italic;
}

/* ── Summary Card ── */
.summary-section {
    background: var(--parchment);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 1rem 1.2rem;
    margin: 0.6rem 0;
}
.summary-label {
    font-size: 0.68rem;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: #AAA;
    margin-bottom: 0.4rem;
    font-weight: 600;
}
.summary-value { font-size: 0.92rem; color: var(--ink); line-height: 1.7; margin: 0; }

/* ── Tags ── */
.tag {
    display: inline-block;
    padding: 3px 11px;
    border-radius: 20px;
    font-size: 0.78rem;
    font-weight: 600;
    margin: 2px 3px 2px 0;
}
.tag-symptom   { background: var(--matcha-soft);  color: var(--matcha); }
.tag-anxious   { background: var(--torii-soft);   color: var(--torii); }
.tag-calm      { background: var(--matcha-soft);  color: var(--matcha); }
.tag-distressed{ background: var(--gold-soft);    color: var(--gold); }
.tag-confused  { background: var(--indigo-soft);  color: var(--indigo); }
.tag-high      { background: var(--torii-soft);   color: var(--torii); }
.tag-medium    { background: var(--gold-soft);    color: var(--gold); }
.tag-low       { background: var(--matcha-soft);  color: var(--matcha); }

/* ── Doctor Response ── */
.doctor-response-box {
    background: var(--indigo-soft);
    border-left: 3px solid var(--indigo);
    border-radius: 0 8px 8px 0;
    padding: 1rem 1.2rem;
    font-size: 0.93rem;
    color: var(--ink);
    line-height: 1.8;
    margin: 0.8rem 0;
}

/* ── Patient Response (translated back) ── */
.patient-response-box {
    background: var(--gold-soft);
    border-left: 3px solid var(--gold);
    border-radius: 0 8px 8px 0;
    padding: 1rem 1.2rem;
    font-size: 0.93rem;
    color: var(--ink);
    line-height: 1.8;
    margin: 0.8rem 0;
}

/* ── Empty State ── */
.empty-state {
    text-align: center;
    padding: 3rem 1rem;
    color: #CCC;
}
.empty-icon { font-size: 3rem; margin-bottom: 0.8rem; }
.empty-text { font-size: 0.88rem; }

/* ── Divider ── */
.divider-col { border-right: 1.5px solid var(--border); min-height: 600px; }

/* ── Buttons ── */
.stButton > button {
    border-radius: 10px !important;
    font-family: 'Noto Sans JP', sans-serif !important;
    font-weight: 600 !important;
    letter-spacing: 0.3px !important;
}

.tts-banner {
    background: var(--gold-soft);
    border: 1px solid #E0C060;
    border-radius: 8px;
    padding: 0.5rem 0.8rem;
    font-size: 0.8rem;
    color: var(--gold);
    margin-top: 0.5rem;
    text-align: center;
}

.welcome-text {
    font-size: 1.1rem;
    color: var(--matcha);
    font-weight: 500;
    margin-bottom: 0.3rem;
}
</style>
""", unsafe_allow_html=True)

# ─── Session State ─────────────────────────────────────────────────────────────
defaults = {
    "session_active": False,
    "patient_language": "Thai",
    "transcript": "",
    "analysis": None,
    "doctor_response": "",
    "translated_back": "",
    "tts_played": False,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ─── Header ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="app-header">
    <p class="app-title">Omotenashi<span>Care</span></p>
    <p class="app-subtitle">おもてなしケア &nbsp;·&nbsp; AI Medical Bridge for Japan &nbsp;·&nbsp; Powered by MiniMax · Agora</p>
</div>
""", unsafe_allow_html=True)

# ─── Session Banner ────────────────────────────────────────────────────────────
if st.session_state.session_active:
    lang = st.session_state.patient_language
    greeting = LANGUAGE_GREETINGS.get(lang, "Welcome")
    st.markdown(f"""
    <div class="session-banner">
        <span class="live-dot"></span>
        Session Active &nbsp;|&nbsp; Patient language: <strong>{lang}</strong>
        &nbsp;|&nbsp; "{greeting}"
    </div>
    """, unsafe_allow_html=True)

# ─── Two Panel Layout ─────────────────────────────────────────────────────────
col_patient, col_div, col_doctor = st.columns([5, 0.08, 5])

# ══════════════════════════════════════════════════════════════════════════════
# PATIENT PANEL
# ══════════════════════════════════════════════════════════════════════════════
with col_patient:
    st.markdown("""
    <div class="panel-card">
        <span class="role-badge badge-patient">🧑 Patient / 患者</span>
        <p class="panel-title">Describe your symptoms</p>
        <p class="panel-sub">Speak or type in your language — we handle everything else</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    # Language selector
    selected_lang = st.selectbox(
        "🌏 Your language / あなたの言語",
        LANGUAGES,
        index=LANGUAGES.index(st.session_state.patient_language),
    )
    st.session_state.patient_language = selected_lang

    if not st.session_state.session_active:
        st.write("")
        if st.button("⛩️ Start Session / セッション開始", use_container_width=True, type="primary"):
            st.session_state.session_active = True
            st.rerun()
        st.caption("Press to connect with the doctor / 医師と接続します")

    else:
        st.write("")
        symptom_input = st.text_area(
            "💬 How do you feel? / どのように感じますか？",
            placeholder=f"Describe your symptoms in {selected_lang}...\n\nExample (Thai): ฉันรู้สึกหนักที่หน้าอก โดยเฉพาะเวลาขึ้นบันได และรู้สึกวิงเวียนตอนเช้า",
            height=140,
            key="symptom_text"
        )

        st.markdown('<div class="tts-banner">🎙️ Voice input via Agora + MiniMax STT — live when API keys connected tomorrow</div>', unsafe_allow_html=True)

        st.write("")
        c1, c2 = st.columns([3, 1])
        with c1:
            send = st.button("📤 Send to Doctor / 医師に送る",
                             use_container_width=True, type="primary",
                             disabled=not symptom_input.strip())
        with c2:
            if st.button("🔄 Reset", use_container_width=True):
                for k in ["transcript", "analysis", "doctor_response", "translated_back", "tts_played"]:
                    st.session_state[k] = "" if k != "analysis" and k != "tts_played" else None if k == "analysis" else False
                st.rerun()

        if send and symptom_input.strip():
            st.session_state.transcript = symptom_input
            with st.spinner("🤲 Analyzing with care... / 丁寧に分析中..."):
                time.sleep(1.5)
                st.session_state.analysis = mock_analyze_symptoms(
                    symptom_input, st.session_state.patient_language
                )
            st.rerun()

        # Show what was sent
        if st.session_state.transcript:
            st.markdown("**What you said:**")
            st.markdown(f'<div class="transcript-box">"{st.session_state.transcript}"</div>',
                        unsafe_allow_html=True)

        # Show doctor's reply translated back
        if st.session_state.translated_back:
            st.markdown(f"**Doctor's response in {selected_lang}:**")
            st.markdown(f'<div class="patient-response-box">🩺 {st.session_state.translated_back}</div>',
                        unsafe_allow_html=True)
            st.markdown('<div class="tts-banner">🔊 MiniMax TTS will speak this warmly in your language — live tomorrow</div>',
                        unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# DOCTOR PANEL
# ══════════════════════════════════════════════════════════════════════════════
with col_doctor:
    st.markdown("""
    <div class="panel-card">
        <span class="role-badge badge-doctor">👨‍⚕️ Doctor / 医師</span>
        <p class="panel-title">Patient Clinical Summary</p>
        <p class="panel-sub">AI-structured note — ready for diagnosis</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    if not st.session_state.session_active:
        st.markdown('<div class="empty-state"><div class="empty-icon">⏳</div><div class="empty-text">Waiting for session to begin...</div></div>',
                    unsafe_allow_html=True)

    elif st.session_state.analysis is None:
        st.markdown('<div class="empty-state"><div class="empty-icon">👂</div><div class="empty-text">Waiting for patient to describe symptoms...</div></div>',
                    unsafe_allow_html=True)

    else:
        a = st.session_state.analysis
        lang = st.session_state.patient_language

        # ── Sentiment + Urgency row ──
        col_s, col_u = st.columns(2)
        with col_s:
            s = a.get("sentiment", "calm")
            st.markdown(f'<span class="tag tag-{s}">心理状態 · {s.upper()}</span>', unsafe_allow_html=True)
        with col_u:
            u = a.get("urgency", "low")
            st.markdown(f'<span class="tag tag-{u}">緊急度 · {u.upper()}</span>', unsafe_allow_html=True)

        st.write("")

        # ── Patient said (translated) ──
        st.markdown(f"""
        <div class="summary-section">
            <div class="summary-label">患者の発言 (日本語訳) — Patient said in Japanese</div>
            <p class="summary-value">{a.get('translation_jp', '')}</p>
        </div>
        """, unsafe_allow_html=True)

        # ── Detected symptoms ──
        symptoms = a.get("symptoms", [])
        if symptoms:
            pills = "".join([f'<span class="tag tag-symptom">• {s}</span>' for s in symptoms])
            st.markdown(f"""
            <div class="summary-section">
                <div class="summary-label">検出された症状 — Detected Symptoms</div>
                <p class="summary-value">{pills}</p>
            </div>
            """, unsafe_allow_html=True)

        # ── Clinical note ──
        st.markdown(f"""
        <div class="summary-section">
            <div class="summary-label">🩺 臨床メモ — Clinical Note for Doctor</div>
            <p class="summary-value">{a.get('doctor_summary', '')}</p>
        </div>
        """, unsafe_allow_html=True)

        # ── Patient language note ──
        st.markdown(f"""
        <div class="summary-section">
            <div class="summary-label">🌏 Patient Language</div>
            <p class="summary-value">{lang} — Response will be translated and spoken by MiniMax TTS</p>
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        # ── Doctor response ──
        st.markdown("**Your response to patient:**")
        doctor_input = st.text_area(
            label="doctor response",
            label_visibility="collapsed",
            placeholder="日本語または英語で返答してください...\nExample: 心電図検査をお勧めします。検査まで安静にしてください。",
            height=100,
            key="doctor_input"
        )

        if st.button("📨 Send & Translate to Patient / 患者に送信",
                     use_container_width=True, type="primary",
                     disabled=not doctor_input.strip()):
            with st.spinner("Translating with Omotenashi..."):
                time.sleep(1.0)
                translated = mock_doctor_response_translate(doctor_input, lang)
                st.session_state.doctor_response = doctor_input
                st.session_state.translated_back = translated
            st.rerun()

        if st.session_state.doctor_response:
            st.markdown("**You said:**")
            st.markdown(f'<div class="doctor-response-box">{st.session_state.doctor_response}</div>',
                        unsafe_allow_html=True)
            st.success(f"✅ Translated and delivered in {lang}")

# ─── Footer ───────────────────────────────────────────────────────────────────
st.write("")
st.markdown("---")
c1, c2, c3 = st.columns(3)
with c1:
    st.caption("⛩️ **Omotenashi Care** — Hackathon 2025")
with c2:
    st.caption("🔧 TRAE · MiniMax · Agora")
with c3:
    st.caption("🏥 Track: Omotenashi AI · No patient left behind")
