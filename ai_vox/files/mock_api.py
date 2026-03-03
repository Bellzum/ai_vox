"""
mock_api.py — Omotenashi Care
─────────────────────────────────────────────────────────────────────
All mock responses live here.
Tomorrow: replace each mock function with the real API call shown below.
─────────────────────────────────────────────────────────────────────
"""

# ─── MOCK DATA ────────────────────────────────────────────────────────────────

MOCK_ANALYSES = {
    "chest": {
        "translation_jp": "階段を上るときに特に胸が重く感じます。毎朝めまいもあります。",
        "symptoms": ["Chest heaviness on exertion", "Morning dizziness", "Possible dyspnea"],
        "sentiment": "anxious",
        "urgency": "high",
        "doctor_summary": "患者は労作時の胸部圧迫感と起立性めまいを訴えています。心臓疾患（狭心症・心不全）の可能性があります。心電図・血圧測定を優先してください。"
    },
    "stomach": {
        "translation_jp": "食後に腹部が痛みます。3日間下痢が続いており、食欲がありません。",
        "symptoms": ["Post-meal abdominal pain", "Diarrhea (3 days)", "Loss of appetite"],
        "sentiment": "distressed",
        "urgency": "medium",
        "doctor_summary": "患者は食後腹痛・3日間の下痢・食欲不振を訴えています。感染性腸炎またはIBSの可能性があります。脱水評価が必要です。"
    },
    "head": {
        "translation_jp": "2日間頭痛が続いています。光が眩しく、少し吐き気もあります。",
        "symptoms": ["Persistent headache 2 days", "Photophobia", "Nausea"],
        "sentiment": "distressed",
        "urgency": "medium",
        "doctor_summary": "患者は2日間持続する頭痛・光過敏・悪心を訴えています。片頭痛の可能性が高いですが、髄膜炎除外のため神経学的評価を考慮してください。"
    },
    "fever": {
        "translation_jp": "昨日から熱があります。38度以上で、喉も痛いです。",
        "symptoms": ["Fever >38°C since yesterday", "Sore throat", "General malaise"],
        "sentiment": "anxious",
        "urgency": "medium",
        "doctor_summary": "患者は発熱（38度以上）・咽頭痛を訴えています。細菌性咽頭炎またはインフルエンザの可能性があります。迅速検査を推奨します。"
    },
    "default": {
        "translation_jp": "体調が優れません。具体的な症状を説明するのが難しい状況です。",
        "symptoms": ["General malaise", "Difficulty describing symptoms"],
        "sentiment": "confused",
        "urgency": "low",
        "doctor_summary": "患者は全身倦怠感を訴えていますが症状の説明が困難です。詳細な問診と基本的な身体診察が必要です。"
    }
}

MOCK_TRANSLATIONS = {
    "Thai": {
        "ecg":     "แพทย์แนะนำให้ตรวจคลื่นไฟฟ้าหัวใจ (ECG) กรุณาพักผ่อนและหลีกเลี่ยงการออกกำลังกายก่อนการตรวจ",
        "blood":   "แพทย์ขอให้เจาะเลือดเพื่อตรวจหาสาเหตุ ผลจะทราบใน 2-3 ชั่วโมง",
        "rest":    "แพทย์แนะนำให้พักผ่อนและดื่มน้ำมากๆ หากอาการไม่ดีขึ้นใน 2 วัน กรุณากลับมาพบแพทย์",
        "xray":    "แพทย์แนะนำให้เอกซเรย์ทรวงอก กรุณารอที่ห้องรอ",
        "default": "แพทย์รับทราบอาการของคุณแล้ว กรุณารอเพื่อรับการตรวจเพิ่มเติม ไม่ต้องกังวล",
    },
    "Vietnamese": {
        "ecg":     "Bác sĩ khuyên làm điện tâm đồ (ECG). Vui lòng ngồi nghỉ và không tập thể dục trước xét nghiệm.",
        "blood":   "Bác sĩ yêu cầu xét nghiệm máu. Kết quả trong 2-3 giờ.",
        "rest":    "Bác sĩ khuyên nghỉ ngơi và uống đủ nước. Quay lại nếu không cải thiện sau 2 ngày.",
        "xray":    "Bác sĩ yêu cầu chụp X-quang ngực. Vui lòng chờ tại phòng chờ.",
        "default": "Bác sĩ đã ghi nhận triệu chứng. Vui lòng chờ để được khám thêm. Đừng lo lắng.",
    },
    "Chinese": {
        "ecg":     "医生建议做心电图检查。请坐下休息，检查前不要运动。",
        "blood":   "医生要求抽血检查。结果将在2-3小时内出来。",
        "rest":    "医生建议休息并多喝水。如果2天内症状未改善，请再次就诊。",
        "xray":    "医生要求胸部X光检查。请在候诊室等候。",
        "default": "医生已记录您的症状。请等待进一步检查。不用担心。",
    },
    "Korean": {
        "ecg":     "의사가 심전도 검사를 권장합니다. 검사 전에 앉아서 쉬고 운동을 피하세요.",
        "blood":   "의사가 혈액 검사를 요청했습니다. 결과는 2-3시간 내에 나옵니다.",
        "rest":    "의사는 휴식과 충분한 수분 섭취를 권장합니다. 2일 후에도 증상이 지속되면 다시 방문하세요.",
        "xray":    "의사가 흉부 X선 촬영을 요청했습니다. 대기실에서 기다려 주세요.",
        "default": "의사가 증상을 메모했습니다. 추가 검사를 위해 기다려 주세요. 걱정하지 마세요.",
    },
    "English": {
        "ecg":     "The doctor recommends an ECG. Please sit and rest — avoid physical exertion before the test.",
        "blood":   "The doctor has requested a blood test. Results will be ready in 2-3 hours.",
        "rest":    "The doctor advises rest and hydration. Return if symptoms don't improve within 2 days.",
        "xray":    "The doctor has requested a chest X-ray. Please wait in the waiting room.",
        "default": "The doctor has noted your symptoms. Please wait for further examination. Don't worry.",
    },
    "Indonesian": {
        "ecg":     "Dokter menyarankan EKG. Silakan duduk dan istirahat, hindari olahraga sebelum tes.",
        "blood":   "Dokter meminta tes darah. Hasilnya akan keluar dalam 2-3 jam.",
        "rest":    "Dokter menyarankan istirahat dan minum air yang cukup. Kembali jika gejala tidak membaik dalam 2 hari.",
        "default": "Dokter telah mencatat gejala Anda. Silakan tunggu pemeriksaan lebih lanjut.",
    },
}

SENTIMENT_DEFAULTS = {
    "Thai": "anxious", "Vietnamese": "distressed", "Chinese": "calm",
    "Korean": "confused", "English": "calm", "Indonesian": "anxious",
}


# ─── MOCK FUNCTIONS ───────────────────────────────────────────────────────────

def mock_analyze_symptoms(text: str, language: str) -> dict:
    """
    Mock symptom analysis.
    ─────────────────────────────────────────────────────────────────────────
    REAL API (MiniMax) — replace this entire function tomorrow:

    import requests, json
    from config import MINIMAX_API_KEY, MINIMAX_SYSTEM_PROMPT

    def real_analyze_symptoms(text: str, language: str) -> dict:
        res = requests.post(
            "https://api.minimax.chat/v1/text/chatcompletion_v2",
            headers={
                "Authorization": f"Bearer {MINIMAX_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "abab6.5s-chat",
                "messages": [
                    {"role": "system", "content": MINIMAX_SYSTEM_PROMPT},
                    {"role": "user",   "content": f"Patient language: {language}\nPatient said: {text}"}
                ],
                "temperature": 0.2,
                "max_tokens": 800
            }
        )
        content = res.json()["choices"][0]["message"]["content"]
        # Strip any markdown fences if present
        content = content.replace("```json","").replace("```","").strip()
        return json.loads(content)
    ─────────────────────────────────────────────────────────────────────────
    """
    t = text.lower()
    if any(w in t for w in ["chest","heart","heavy","breath","หน้าอก","หัวใจ","胸","흉","dada"]):
        result = MOCK_ANALYSES["chest"].copy()
    elif any(w in t for w in ["stomach","diarr","nausea","abdom","ท้อง","腹","배","perut"]):
        result = MOCK_ANALYSES["stomach"].copy()
    elif any(w in t for w in ["head","migraine","dizzy","light","ปวดหัว","頭","두통","kepala"]):
        result = MOCK_ANALYSES["head"].copy()
    elif any(w in t for w in ["fever","temperature","hot","ไข้","熱","열","demam"]):
        result = MOCK_ANALYSES["fever"].copy()
    else:
        result = MOCK_ANALYSES["default"].copy()

    if language in SENTIMENT_DEFAULTS:
        result["sentiment"] = SENTIMENT_DEFAULTS[language]

    return result


def mock_doctor_response_translate(doctor_text: str, target_language: str) -> str:
    """
    Mock doctor response translation.
    ─────────────────────────────────────────────────────────────────────────
    REAL API (MiniMax) — replace tomorrow:

    def real_doctor_response_translate(doctor_text: str, target_language: str) -> str:
        prompt = f"Translate the following doctor's message to {target_language}. Keep it warm, clear, and reassuring. Doctor said: {doctor_text}"
        res = requests.post(
            "https://api.minimax.chat/v1/text/chatcompletion_v2",
            headers={"Authorization": f"Bearer {MINIMAX_API_KEY}", "Content-Type": "application/json"},
            json={
                "model": "abab6.5s-chat",
                "messages": [
                    {"role": "system", "content": "You are a warm medical interpreter. Translate doctor messages with empathy and clarity."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.3
            }
        )
        return res.json()["choices"][0]["message"]["content"]
    ─────────────────────────────────────────────────────────────────────────
    REAL TTS (MiniMax T2A) — add after translation:

    def real_speak_to_patient(text: str, language: str):
        voice_map = {"Thai": "female-thai-1", "Vietnamese": "female-viet-1", "Chinese": "female-zh-1"}
        voice_id = voice_map.get(language, "female-en-1")
        res = requests.post(
            "https://api.minimax.chat/v1/t2a_v2",
            headers={"Authorization": f"Bearer {MINIMAX_API_KEY}", "Content-Type": "application/json"},
            json={"model": "speech-01-turbo", "text": text, "voice_setting": {"voice_id": voice_id, "speed": 0.9, "emotion": "gentle"}}
        )
        audio_bytes = res.content  # play via Agora or st.audio()
        return audio_bytes
    ─────────────────────────────────────────────────────────────────────────
    """
    t = doctor_text.lower()
    lang_map = MOCK_TRANSLATIONS.get(target_language, MOCK_TRANSLATIONS["English"])

    if any(w in t for w in ["ecg","ekg","electrocard","心電図","심전도"]):
        return lang_map["ecg"]
    elif any(w in t for w in ["blood","採血","혈액","xét nghiệm máu","tes darah"]):
        return lang_map["blood"]
    elif any(w in t for w in ["xray","x-ray","x線","レントゲン","엑스레이"]):
        return lang_map.get("xray", lang_map["default"])
    elif any(w in t for w in ["rest","休","nghỉ","พัก","휴식","istirahat"]):
        return lang_map["rest"]
    else:
        return lang_map["default"]


def mock_tts_response(text: str, language: str) -> bytes:
    """
    Mock TTS — returns empty bytes.
    Real implementation: use MiniMax T2A API (see stub above).
    """
    return b""
