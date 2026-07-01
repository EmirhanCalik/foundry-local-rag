"""Interaktif quiz ve degerlendirme / Interactive quiz and evaluation"""
import streamlit as st

st.set_page_config(page_title="Quiz | RAG Assistant", page_icon="📊", layout="centered")

if "lang" not in st.session_state:
    st.session_state["lang"] = "TR"

col1, col2 = st.columns([8, 2])
with col1:
    st.title("📊 Quiz")
with col2:
    btn_label = "🇬🇧 Switch to EN" if st.session_state["lang"] == "TR" else "🇹🇷 TR'ye geç"
    if st.button(btn_label):
        st.session_state["lang"] = "EN" if st.session_state["lang"] == "TR" else "TR"
        st.rerun()

TR = st.session_state["lang"] == "TR"

QUIZZES = {
    "week1": {
        "title": "Hafta 1 — RAG & Foundry Local" if TR else "Week 1 — RAG & Foundry Local",
        "questions": [
            {
                "q": "RAG kısaltması neyi ifade eder? / What does RAG stand for?",
                "options": [
                    "Random Access Generation",
                    "Retrieval-Augmented Generation",
                    "Rapid AI Generation",
                    "Recursive Augmented Grammar"
                ],
                "answer": 1,
                "explanation": "RAG = Retrieve (Getir) + Augment (Zenginleştir) + Generate (Üret). Bu 3 adım LLM'in daha doğru cevaplar vermesini sağlar."
            },
            {
                "q": "Foundry Local'in en önemli özelliği? / Most important feature of Foundry Local?",
                "options": [
                    "Bulut tabanlı çalışır / Works on cloud",
                    "Sadece GPU ile çalışır / Only works with GPU",
                    "Çıkarım için internet gerekmez / No internet for inference",
                    "Yalnızca Windows'ta çalışır / Only works on Windows"
                ],
                "answer": 2,
                "explanation": "Foundry Local modelleri yerel çalıştırır. Çıkarım (inference) için internet bağlantısı gerekmez. İlk model indirmesi gerektirir."
            },
            {
                "q": "RAG'ın doğru adım sırası? / Correct order of RAG steps?",
                "options": [
                    "Generate → Retrieve → Augment",
                    "Augment → Generate → Retrieve",
                    "Retrieve → Augment → Generate",
                    "Retrieve → Generate → Augment"
                ],
                "answer": 2,
                "explanation": "Önce ilgili belgeler GETİRİLİR (Retrieve), sonra prompt ZENGİNLEŞTİRİLİR (Augment), en son cevap ÜRETİLİR (Generate)."
            },
            {
                "q": "`if __name__ == '__main__':` ne zaman çalışır? / When does it run?",
                "options": [
                    "Import edildiğinde / When imported",
                    "Doğrudan çalıştırıldığında / When run directly",
                    "Her zaman / Always",
                    "Hiçbir zaman / Never"
                ],
                "answer": 1,
                "explanation": "`python dosya.py` ile çalıştırıldığında __name__ == '__main__' olur → if bloğu çalışır. Import edildiğinde çalışmaz."
            },
            {
                "q": "`requirements.txt` ne için? / What is requirements.txt for?",
                "options": [
                    "Proje açıklaması / Project description",
                    "Python sürümü / Python version",
                    "Gerekli paketler / Required packages",
                    "Test sonuçları / Test results"
                ],
                "answer": 2,
                "explanation": "`pip install -r requirements.txt` komutu bu dosyayı okuyarak tüm bağımlılıkları kurar. Projeyi başka ortamlarda çalıştırmak için gereklidir."
            },
        ],
        "open_questions": [
            {
                "q": "RAG, doğrudan LLM kullanımından neden daha doğru sonuçlar verir? / Why does RAG give more accurate results?",
                "answer_key": "RAG, LLM'e cevap üretmeden önce gerçek belgelerden alınan bağlam sağlar. LLM kendi eğitim verisine değil, verilen belgelere dayanarak cevap üretir. Bu 'hallucination'ı azaltır ve cevapların kaynağını belirtmeyi sağlar."
            },
            {
                "q": "Foundry Local'in 1 avantajı ve 1 dezavantajını yaz. / Write 1 advantage and 1 disadvantage.",
                "answer_key": "Avantaj: İnternet bağlantısı gerektirmez (çıkarım için), veri gizliliği sağlar, ücretsizdir. Dezavantaj: İlk kurulumda model indirmesi gerekir (~3 GB), bulut modellerine kıyasla yavaş çalışabilir."
            },
        ]
    },
    "week2": {
        "title": "Hafta 2 — Embedding & SQLite" if TR else "Week 2 — Embedding & SQLite",
        "questions": [
            {
                "q": "Cosine similarity değer aralığı? / Cosine similarity value range?",
                "options": ["0 ile 100 / 0 to 100", "-1 ile 1", "0 ile 1", "-∞ ile +∞"],
                "answer": 1,
                "explanation": "cos(θ) -1 ile 1 arasındadır. cos(0°)=1 (aynı yön), cos(90°)=0 (dik), cos(180°)=-1 (zıt)."
            },
            {
                "q": "Cosine similarity 1.0 ne anlama gelir? / What does cosine similarity 1.0 mean?",
                "options": [
                    "Tamamen zıt / Completely opposite",
                    "Dik açılı / Perpendicular",
                    "Tamamen aynı yönde / Exactly same direction",
                    "Alakasız / Unrelated"
                ],
                "answer": 2,
                "explanation": "1.0 = vektörler tamamen aynı yönde = metinlerin anlamları neredeyse identik. Gerçekte bu değer çok nadiren görülür."
            },
            {
                "q": "SQLite'ın en büyük avantajı? / SQLite's biggest advantage?",
                "options": [
                    "Çok kullanıcı desteği / Multi-user support",
                    "Ayrı sunucu gerekmez / No separate server",
                    "En hızlı DB / Fastest database",
                    "Sadece sayısal veri / Only numerical data"
                ],
                "answer": 1,
                "explanation": "SQLite tek bir .db dosyasında çalışır, kurulum gerekmez ve Python'a dahildir. sqlite3.connect('file.db') ile anında bağlanılır."
            },
            {
                "q": "RAG'da embedding modeli ne için kullanılır? / Embedding model's role in RAG?",
                "options": [
                    "Cevap üretmek / Generate answers",
                    "Metin → vektör dönüşümü / Text → vector conversion",
                    "DB sorguları / DB queries",
                    "Web arayüzü / Web interface"
                ],
                "answer": 1,
                "explanation": "Embedding modeli hem belgeleri hem de kullanıcı sorgusunu vektöre çevirir. Bu sayede cosine similarity ile anlam araması yapılabilir."
            },
            {
                "q": "System prompt ne işe yarar? / What does a system prompt do?",
                "options": [
                    "Kullanıcı sorusu / User's question",
                    "DB bağlantısı / DB connection",
                    "Modelin davranışını belirler / Defines model behavior",
                    "Model indirmesi / Model download"
                ],
                "answer": 2,
                "explanation": "System prompt modele rolünü ve davranış kurallarını söyler. RAG'da 'sadece bağlamı kullan' ve 'bilmiyorsan söyle' talimatları buraya yazılır."
            },
        ],
        "open_questions": [
            {
                "q": "Cosine similarity formülünü yaz ve A·B terimini açıkla. / Write the formula and explain A·B.",
                "answer_key": "cos(θ) = (A·B) / (|A| × |B|). A·B = nokta çarpım = her pozisyondaki elemanları çarpıp topla: Σ(aᵢ × bᵢ). |A| = büyüklük = √(Σaᵢ²). Payda normalizasyon yapar, sonucu -1 ile 1 arasına sıkıştırır."
            },
            {
                "q": "Embedding neden LIKE aramasından daha iyidir? / Why is embedding better than LIKE search?",
                "answer_key": "LIKE '%kelime%' sadece tam kelime eşleştirmesi yapar. 'araba' sorgusu 'otomobil' içeriğiyle eşleşmez. Embedding anlam benzerliğini ölçer — farklı kelimelerle yazılmış aynı anlam bulunabilir."
            },
        ]
    }
}

# ── Quiz seçimi / Quiz selection ─────────────────────────────────────────────
selected = st.radio(
    "Quiz seç / Select quiz:" if TR else "Select quiz:",
    options=list(QUIZZES.keys()),
    format_func=lambda k: QUIZZES[k]["title"],
    horizontal=True
)

quiz = QUIZZES[selected]
st.header(quiz["title"])

# ── Çoktan seçmeli / Multiple choice ─────────────────────────────────────────
st.subheader("Bölüm A — Çoktan Seçmeli / Multiple Choice" if TR else "Section A — Multiple Choice")

answers = {}
for i, q in enumerate(quiz["questions"]):
    st.markdown(f"**{i+1}. {q['q']}**")
    choice = st.radio(
        "", q["options"],
        key=f"{selected}_q{i}",
        index=None,
        label_visibility="collapsed"
    )
    answers[i] = choice

if st.button("✅ Cevapları Kontrol Et / Check Answers" if TR else "✅ Check Answers"):
    score = 0
    for i, q in enumerate(quiz["questions"]):
        correct = q["options"][q["answer"]]
        user = answers.get(i)
        if user == correct:
            st.success(f"**{i+1}.** ✓ " + ("Doğru!" if TR else "Correct!"))
            score += 1
        elif user is None:
            st.warning(f"**{i+1}.** " + ("Cevap verilmedi." if TR else "Not answered."))
        else:
            correct_label = "Doğru cevap / Correct" if TR else "Correct"
            st.error(f"**{i+1}.** ✗ " + ("Yanlış. " if TR else "Wrong. ") + f"{correct_label}: **{correct}**")

        with st.expander("💡 " + ("Açıklama" if TR else "Explanation")):
            st.info(q["explanation"])

    st.divider()
    total = len(quiz["questions"])
    pct = int(score / total * 100)
    st.metric(
        "Çoktan Seçmeli Skor / MC Score" if TR else "MC Score",
        f"{score}/{total}",
        f"{pct}%"
    )
    if pct == 100:
        st.balloons()
        st.success("🏆 " + ("Mükemmel! Tüm sorular doğru!" if TR else "Perfect score! All correct!"))
    elif pct >= 60:
        st.info("📚 " + ("Güzel iş! Yanlış soruları handbook'tan tekrar çalış." if TR else "Good job! Review wrong answers in the handbook."))
    else:
        st.warning("💪 " + ("Çalışmaya devam! Handbook Hafta 1/2'ye bak." if TR else "Keep studying! Check Handbook Week 1/2."))

# ── Açık uçlu / Open-ended ───────────────────────────────────────────────────
st.divider()
st.subheader("Bölüm B — Açık Uçlu / Open-Ended" if TR else "Section B — Open-Ended")

for i, oq in enumerate(quiz["open_questions"]):
    st.markdown(f"**{i+1}. {oq['q']}**")
    st.text_area(
        "Cevabınız / Your answer:" if TR else "Your answer:",
        key=f"{selected}_open{i}",
        height=100,
        placeholder="Buraya yaz / Write here..."
    )
    with st.expander("📖 " + ("Cevap Anahtarı / Answer Key" if TR else "Answer Key")):
        st.success(oq["answer_key"])

# ── Sıfırla / Reset ─────────────────────────────────────────────────────────
st.divider()
if st.button("🔄 " + ("Testi Sıfırla / Reset Quiz" if TR else "Reset Quiz")):
    for key in list(st.session_state.keys()):
        if key.startswith(selected + "_"):
            del st.session_state[key]
    st.rerun()
