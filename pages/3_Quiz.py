"""Interaktif quiz ve degerlendirme / Interactive quiz and evaluation"""
import streamlit as st

st.set_page_config(page_title="Quiz | RAG Platform", page_icon="📊", layout="centered")

st.markdown("""
<style>
.page-header {
    background: linear-gradient(135deg, #d83b01 0%, #a02800 100%);
    border-radius: 14px; padding: 28px 36px; color: white; margin-bottom: 28px;
}
.page-header h2 { margin: 0 0 6px 0; font-size: 1.8rem; font-weight: 700; }
.page-header p  { margin: 0; opacity: 0.85; font-size: 1rem; }

.q-card {
    background: white;
    border: 1px solid #e8e8e8;
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 16px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
}
.q-num {
    display: inline-block;
    background: #d83b01; color: white;
    border-radius: 50%; width: 28px; height: 28px;
    text-align: center; line-height: 28px;
    font-weight: 700; font-size: 0.85rem; margin-right: 10px;
}
.q-text { font-weight: 600; font-size: 1rem; color: #1a1a1a; }

.score-great { color: #107c10; font-size: 1.1rem; font-weight: 700; }
.score-ok    { color: #0078d4; font-size: 1.1rem; font-weight: 700; }
.score-low   { color: #d83b01; font-size: 1.1rem; font-weight: 700; }

.open-q {
    background: #f8f9fa;
    border-left: 4px solid #d83b01;
    border-radius: 0 8px 8px 0;
    padding: 14px 18px;
    margin-bottom: 10px;
    font-weight: 600;
}
.answer-key {
    background: #e8f5e9;
    border: 1px solid #a5d6a7;
    border-radius: 8px;
    padding: 12px 16px;
    font-size: 0.92rem;
    color: #1b5e20;
}
</style>
""", unsafe_allow_html=True)

# ── Lang ──────────────────────────────────────────────────────────────────────
if "lang" not in st.session_state:
    st.session_state["lang"] = "TR"

c1, c2 = st.columns([9, 1])
with c2:
    if st.button("🇬🇧 EN" if st.session_state["lang"] == "TR" else "🇹🇷 TR"):
        st.session_state["lang"] = "EN" if st.session_state["lang"] == "TR" else "TR"
        st.rerun()

TR = st.session_state["lang"] == "TR"

if TR:
    st.markdown("""<div class="page-header">
        <h2>📊 Quiz</h2>
        <p>Hafta 1 veya Hafta 2 seç · 5 çoktan seçmeli · 2 açık uçlu · Anında değerlendirme</p>
    </div>""", unsafe_allow_html=True)
else:
    st.markdown("""<div class="page-header">
        <h2>📊 Quiz</h2>
        <p>Select Week 1 or Week 2 · 5 multiple choice · 2 open-ended · Instant feedback</p>
    </div>""", unsafe_allow_html=True)

# ── Quiz data ─────────────────────────────────────────────────────────────────
QUIZZES = {
    "week1": {
        "title": "Hafta 1 — RAG & Foundry Local",
        "questions": [
            {
                "q": "RAG kısaltması neyi ifade eder? / What does RAG stand for?",
                "options": ["Random Access Generation", "Retrieval-Augmented Generation",
                            "Rapid AI Generation", "Recursive Augmented Grammar"],
                "answer": 1,
                "explanation": "RAG = **Retrieve** (Getir) + **Augment** (Zenginleştir) + **Generate** (Üret). Bu 3 adım LLM'in gerçek belgelere dayanarak cevap üretmesini sağlar.",
            },
            {
                "q": "Foundry Local'in en önemli özelliği hangisidir? / Most important feature?",
                "options": ["Bulut tabanlı çalışır / Works on cloud",
                            "Sadece GPU ile çalışır / Only works with GPU",
                            "Çıkarım için internet gerekmez / No internet for inference",
                            "Yalnızca Windows'ta çalışır / Only on Windows"],
                "answer": 2,
                "explanation": "Foundry Local modelleri yerel çalıştırır. **Çıkarım (inference) için** internet gerekmez. İlk model indirmesi gerektirir ama sonrasında tamamen offline.",
            },
            {
                "q": "RAG'ın doğru adım sırası? / Correct order of RAG steps?",
                "options": ["Generate → Retrieve → Augment", "Augment → Generate → Retrieve",
                            "Retrieve → Augment → Generate", "Retrieve → Generate → Augment"],
                "answer": 2,
                "explanation": "**Retrieve** → ilgili belgeler bulunur · **Augment** → prompt zenginleştirilir · **Generate** → LLM cevap üretir. Sıra değişirse RAG çalışmaz.",
            },
            {
                "q": "`if __name__ == '__main__':` ne zaman çalışır? / When does it run?",
                "options": ["Import edildiğinde / When imported",
                            "Doğrudan çalıştırıldığında / When run directly",
                            "Her zaman / Always", "Hiçbir zaman / Never"],
                "answer": 1,
                "explanation": "`python dosya.py` → `__name__ == '__main__'` → **if bloğu çalışır**. `import dosya` → `__name__ == 'dosya'` → **if bloğu çalışmaz**.",
            },
            {
                "q": "`requirements.txt` ne işe yarar? / What is requirements.txt for?",
                "options": ["Proje açıklaması / Project description",
                            "Python sürümü / Python version",
                            "Gerekli paketler / Required packages",
                            "Test sonuçları / Test results"],
                "answer": 2,
                "explanation": "`pip install -r requirements.txt` bu dosyadaki tüm paketleri kurar. Projeyi başka bir ortamda çalıştırmak için şarttır.",
            },
        ],
        "open_questions": [
            {
                "q": "RAG neden doğrudan LLM kullanımından daha doğru sonuçlar verir? / Why is RAG more accurate than plain LLM?",
                "answer_key": "RAG, LLM'e cevap üretmeden önce gerçek belgelerden alınan **bağlam** sağlar. LLM kendi eğitim verisine değil, verilen belgelere dayanarak cevap üretir. Bu 'hallucination'ı azaltır — model uyduramaz çünkü cevabın belgede olması gerekir.",
            },
            {
                "q": "Foundry Local'in 1 avantajı ve 1 dezavantajını yaz. / Write 1 advantage and 1 disadvantage.",
                "answer_key": "**Avantaj:** İnternet gerekmez, veri gizliliği sağlar, ücretsiz. **Dezavantaj:** İlk kurulumda ~3 GB indirme gerekir; büyük bulut modellerine (GPT-4 vb.) kıyasla yavaş.",
            },
        ],
    },
    "week2": {
        "title": "Hafta 2 — Embedding & SQLite",
        "questions": [
            {
                "q": "Cosine similarity değer aralığı nedir? / Cosine similarity value range?",
                "options": ["0 ile 100", "-1 ile 1", "0 ile 1", "-∞ ile +∞"],
                "answer": 1,
                "explanation": "cos(θ) matematiksel olarak **-1 ile 1** arasındadır. cos(0°)=1 (aynı yön), cos(90°)=0 (dik), cos(180°)=-1 (zıt). Metin benzerliğinde genellikle 0-1 arasında görülür.",
            },
            {
                "q": "Cosine similarity = 1.0 ne anlama gelir? / What does cosine similarity = 1.0 mean?",
                "options": ["Tamamen zıt / Completely opposite",
                            "Dik açılı / Perpendicular",
                            "Tamamen aynı yönde / Exactly same direction",
                            "Alakasız / Unrelated"],
                "answer": 2,
                "explanation": "1.0 = vektörler **tamamen aynı yönde** = metinlerin anlamları neredeyse identik. Gerçek embedding'lerde 1.0 nadiren görülür; 0.95+ zaten çok benzer sayılır.",
            },
            {
                "q": "SQLite'ın en büyük avantajı? / SQLite's biggest advantage?",
                "options": ["Çok kullanıcı desteği / Multi-user support",
                            "Ayrı sunucu gerekmez / No separate server needed",
                            "En hızlı veritabanıdır / Is the fastest database",
                            "Yalnızca sayısal veri saklar / Only numerical data"],
                "answer": 1,
                "explanation": "SQLite **tek bir .db dosyasında** çalışır. Python'a dahildir, kurulum gerekmez. `sqlite3.connect('file.db')` ile anında bağlanılır. Bu proje için ideal.",
            },
            {
                "q": "RAG'da embedding modeli ne için kullanılır? / Embedding model's role in RAG?",
                "options": ["Cevap üretmek / Generate answers",
                            "Metin → vektör dönüşümü / Text → vector conversion",
                            "Veritabanı sorguları / Database queries",
                            "Web arayüzü / Web interface"],
                "answer": 1,
                "explanation": "Embedding modeli **2 yerde** kullanılır: (1) İngest: belgeler vektöre çevrilerek DB'ye kaydedilir. (2) Sorguda: kullanıcı sorusu vektöre çevrilir ve DB'deki vektörlerle karşılaştırılır.",
            },
            {
                "q": "System prompt ne işe yarar? / What does a system prompt do?",
                "options": ["Kullanıcının sorusunu içerir / Contains user question",
                            "DB bağlantısını yönetir / Manages DB connection",
                            "Modelin davranışını ve rolünü belirler / Defines model behavior and role",
                            "Model indirmesi için kullanılır / Used for model download"],
                "answer": 2,
                "explanation": "System prompt modele **rolünü ve kurallarını** söyler. RAG'da 'sadece bağlamı kullan', 'bilmiyorsan söyle' ve 'kaynak belirt' talimatları buraya yazılır.",
            },
        ],
        "open_questions": [
            {
                "q": "Cosine similarity formülünü yaz ve A·B terimini açıkla. / Write the formula and explain A·B.",
                "answer_key": "**cos(θ) = (A·B) / (|A| × |B|)**\n\n**A·B (nokta çarpım):** Her pozisyondaki elemanları çarpıp topla: Σ(aᵢ × bᵢ)\n\n**|A| (büyüklük):** √(Σaᵢ²) — vektörün uzunluğu\n\nPayda normalizasyon yapar → sonucu -1 ile 1 arasına sıkıştırır.",
            },
            {
                "q": "Embedding neden SQL LIKE aramasından daha iyidir? / Why is embedding better than SQL LIKE search?",
                "answer_key": "**LIKE '%kelime%'** sadece tam kelime eşleştirmesi yapar. 'araba' sorgusu 'otomobil' içeriğiyle eşleşmez.\n\n**Embedding** anlam benzerliğini ölçer — farklı kelimelerle yazılmış aynı anlam bulunabilir. 'car' sorgusu 'automobile' içeriğiyle yüksek benzerlik gösterir.",
            },
        ],
    },
}

# ── Quiz seçimi ───────────────────────────────────────────────────────────────
col_sel1, col_sel2 = st.columns(2)
with col_sel1:
    w1_btn = st.button("📅 Hafta 1 / Week 1 — RAG & Foundry",
                       use_container_width=True,
                       type="primary" if st.session_state.get("active_quiz", "week1") == "week1" else "secondary")
with col_sel2:
    w2_btn = st.button("📅 Hafta 2 / Week 2 — Embedding & SQLite",
                       use_container_width=True,
                       type="primary" if st.session_state.get("active_quiz", "week1") == "week2" else "secondary")

if w1_btn:
    st.session_state["active_quiz"] = "week1"
    st.rerun()
if w2_btn:
    st.session_state["active_quiz"] = "week2"
    st.rerun()

selected = st.session_state.get("active_quiz", "week1")
quiz = QUIZZES[selected]

st.markdown(f"### {quiz['title']}")

# Progress bar
total_q = len(quiz["questions"])
answered = sum(1 for i in range(total_q) if st.session_state.get(f"{selected}_q{i}") is not None)
st.progress(answered / total_q, text=f"{'Cevaplanmış' if TR else 'Answered'}: {answered}/{total_q}")

st.markdown("---")

# ── Bölüm A: Çoktan seçmeli ───────────────────────────────────────────────────
st.subheader("📝 " + ("Bölüm A — Çoktan Seçmeli" if TR else "Section A — Multiple Choice"))

user_answers = {}
for i, q in enumerate(quiz["questions"]):
    st.markdown(f'<div class="q-card"><span class="q-num">{i+1}</span><span class="q-text">{q["q"]}</span></div>', unsafe_allow_html=True)
    user_answers[i] = st.radio(
        "", q["options"],
        key=f"{selected}_q{i}",
        index=None,
        label_visibility="collapsed",
        horizontal=False,
    )
    st.markdown("")

# ── Kontrol et butonu ─────────────────────────────────────────────────────────
if st.button("✅ " + ("Cevapları Kontrol Et" if TR else "Check Answers"),
             use_container_width=True, type="primary"):
    score = 0
    st.markdown("---")
    st.subheader("📊 " + ("Sonuçlar / Results" if TR else "Results"))

    for i, q in enumerate(quiz["questions"]):
        correct = q["options"][q["answer"]]
        user = user_answers.get(i)

        col_res, col_num = st.columns([9, 1])
        with col_num:
            st.markdown(f"<div style='text-align:right; font-size:1.3rem'>{'✅' if user == correct else '❌' if user else '⬜'}</div>", unsafe_allow_html=True)
        with col_res:
            if user == correct:
                st.success(f"**{i+1}.** ✓ " + ("Doğru!" if TR else "Correct!"))
                score += 1
            elif user is None:
                st.warning(f"**{i+1}.** " + ("Cevap verilmedi." if TR else "Not answered.") + f" → **{correct}**")
            else:
                st.error(f"**{i+1}.** ✗ " + ("Yanlış. Doğru cevap: " if TR else "Wrong. Correct: ") + f"**{correct}**")

        with st.expander("💡 " + ("Açıklama" if TR else "Explanation")):
            st.markdown(q["explanation"])

    # Skor kutusu
    st.markdown("---")
    pct = int(score / total_q * 100)

    m1, m2, m3 = st.columns(3)
    m1.metric("Skor / Score", f"{score}/{total_q}")
    m2.metric("Başarı / Success", f"{pct}%")
    m3.metric("Bölüm / Section", "A — MC")

    # Progress
    st.progress(score / total_q)

    if pct == 100:
        st.balloons()
        st.success("🏆 " + ("Mükemmel! 5/5 doğru. Bölüm B'ye geç." if TR else "Perfect! 5/5 correct. Move to Section B."))
    elif pct >= 60:
        st.info("👍 " + (f"İyi iş! {total_q - score} soru yanlış. Açıklamaları kontrol et." if TR else f"Good job! {total_q - score} wrong. Check the explanations."))
    else:
        st.warning("📚 " + ("Biraz daha çalış. Handbook'a bak ve tekrar dene." if TR else "Study a bit more. Check the handbook and try again."))

# ── Bölüm B: Açık uçlu ────────────────────────────────────────────────────────
st.markdown("---")
st.subheader("✍️ " + ("Bölüm B — Açık Uçlu Sorular" if TR else "Section B — Open-Ended Questions"))

if TR:
    st.caption("Cevap anahtarlarını görmek için her sorunun altındaki düğmeye bas.")
else:
    st.caption("Click the button under each question to reveal the answer key.")

for i, oq in enumerate(quiz["open_questions"]):
    st.markdown(f'<div class="open-q">{i+1}. {oq["q"]}</div>', unsafe_allow_html=True)
    st.text_area(
        "Cevabınız / Your answer:" if TR else "Your answer:",
        key=f"{selected}_open{i}",
        height=110,
        placeholder="Buraya yaz / Write here...",
        label_visibility="collapsed",
    )
    with st.expander("🔑 " + ("Cevap Anahtarı / Answer Key" if TR else "Answer Key")):
        st.markdown(f'<div class="answer-key">{oq["answer_key"]}</div>', unsafe_allow_html=True)
    st.markdown("")

# ── Reset ─────────────────────────────────────────────────────────────────────
st.markdown("---")
col_r1, col_r2 = st.columns([3, 1])
with col_r2:
    if st.button("🔄 " + ("Sıfırla" if TR else "Reset"), use_container_width=True):
        for key in list(st.session_state.keys()):
            if key.startswith(f"{selected}_"):
                del st.session_state[key]
        st.rerun()
with col_r1:
    st.caption(f"📁 Tam cevap anahtarı / Full answer key: `tests/answers/{selected}_answers.md`")
