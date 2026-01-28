import streamlit as st

# إعدادات الصفحة
st.set_page_config(page_title="Math Quiz App", layout="wide")

# استيراد التنسيق (CSS) الخاص بك
custom_css = """
<style>
    :root{
      --bg:#f6f8fb; --card:#fff; --ink:#1f2a37; --muted:#6b7280;
      --shadow:0 10px 25px rgba(0,0,0,.08); --radius:18px;
    }
    .main { background: var(--bg); }
    .card{
        background:var(--card); border-radius:var(--radius); 
        box-shadow:var(--shadow); padding:25px; margin:14px 0; 
        border:3px solid #60a5fa; direction: rtl; text-align: right;
    }
    .qnum{
      font-weight:900; font-size:14px; color:#111827; background:#fff; 
      border:1px solid rgba(0,0,0,.08); padding:4px 12px; border_radius:999px;
    }
    .q-ar{ font-size:20px; font-weight:900; margin-bottom:10px; }
    .q-en{ font-size:18px; font-weight:800; color:#374151; direction:ltr; text-align:left; }
    .stRadio > div { direction: rtl; }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# قاعدة بيانات الأسئلة (10 أسئلة × 3 نماذج)
questions_db = {
    1: [
        {"ar": "احسب $(f+g)(x)$ إذا كانت:", "en": "Find $(f+g)(x)$ if:", "eq": "f(x)=3x^2-2x+1, g(x)=x^2+4x-5", "opts": ["$4x^2+2x-4$", "$4x^2-2x-4$", "$2x^2+2x+6$", "$3x^2+4x-5$"]},
        {"ar": "احسب $(f+g)(x)$ إذا كانت:", "en": "Find $(f+g)(x)$ if:", "eq": "f(x)=2x^2+x-3, g(x)=x^2-5x+2", "opts": ["$3x^2-4x-1$", "$3x^2+6x-1$", "$x^2-4x-5$", "$3x^2-4x+5$"]},
        {"ar": "احسب $(f+g)(x)$ إذا كانت:", "en": "Find $(f+g)(x)$ if:", "eq": "f(x)=5x^2-4, g(x)=2x+7", "opts": ["$5x^2+2x+3$", "$7x^2+3$", "$5x^2-2x-11$", "$5x^2+2x+11$"]}
    ],
    2: [
        {"ar": "احسب $(f-g)(x)$ إذا كانت:", "en": "Find $(f-g)(x)$ if:", "eq": "f(x)=2x^2-3x+7, g(x)=5x-4", "opts": ["$2x^2-8x+11$", "$2x^2+2x+3$", "$2x^2-2x+3$", "$2x^2-8x+3$"]},
        {"ar": "احسب $(f-g)(x)$ إذا كانت:", "en": "Find $(f-g)(x)$ if:", "eq": "f(x)=x^2+10, g(x)=x^2-4x", "opts": ["$4x+10$", "$-4x+10$", "$2x^2-4x+10$", "$14x$"]},
        {"ar": "احسب $(f-g)(x)$ إذا كانت:", "en": "Find $(f-g)(x)$ if:", "eq": "f(x)=6x-2, g(x)=8x+5", "opts": ["$-2x-7$", "$-2x+3$", "$14x+3$", "$2x+7$"]}
    ],
    # ... يمكن تكرار نفس النمط لبقية الـ 10 أسئلة
}

# شريط جانبي للتنقل
st.sidebar.title("🔢 لوحة التحكم")
q_idx = st.sidebar.selectbox("اختر السؤال:", range(1, 11))
model_idx = st.sidebar.radio("اختر النموذج التدريبي:", ["نموذج A", "نموذج B", "نموذج C"], index=0)
model_map = {"نموذج A": 0, "نموذج B": 1, "نموذج C": 2}

# عرض السؤال المختار
if q_idx in questions_db:
    q_data = questions_db[q_idx][model_map[model_idx]]
    
    st.markdown(f"""
    <div class="card">
        <span class="qnum">Question {q_idx} - {model_idx}</span>
        <p class="q-ar">{q_data['ar']}</p>
        <p class="q-en">{q_data['en']}</p>
        <div style="font-size:22px; margin:20px 0; text-align:center;">
    """, unsafe_allow_html=True)
    
    st.latex(q_data['eq'])
    
    st.markdown("</div></div>", unsafe_allow_html=True)
    
    # الخيارات التفاعلية
    ans = st.radio("اختر الإجابة الصحيحة:", q_data['opts'], key=f"q{q_idx}_{model_idx}")
    
    if st.button("تحقق من الإجابة"):
        st.success("تم تسجيل إجابتك!")
else:
    st.info("سيتم إضافة بقية النماذج للأسئلة من 3 إلى 10 بنفس الهيكلية.")