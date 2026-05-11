import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from scipy.stats import chi2_contingency

# =========================
# إعداد الصفحة
# =========================
st.set_page_config(
    page_title="منصة المرصد الإعلامي الذكي",
    layout="wide",
    page_icon="🧠"
)

# =========================
# CSS احترافي
# =========================
st.markdown("""
<style>
body {
    background-color: #0b0f19;
    color: white;
}

.stApp {
    background-color: #0b0f19;
}

section[data-testid="stSidebar"] {
    background-color: #111827;
}

.card {
    background-color: #111827;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #d4af37;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# =========================
# هوية المنصة
# =========================
st.markdown("""
# 🧠 منصة المرصد الإعلامي الذكي  
### إعداد الباحث: سعيد عبد الجواد
""")

# =========================
# بيانات الأخبار (بصور)
# =========================
news_data = [
    {
        "title": "وزارة الصحة تعلن خطة تطوير جديدة",
        "type": "حقيقي",
        "img": "https://images.unsplash.com/photo-1584036561566-baf8f5f1b144"
    },
    {
        "title": "تسريب خبر عن أزمة اقتصادية",
        "type": "زائف",
        "img": "https://images.unsplash.com/photo-1526304640581-d334cdbbf45e"
    },
    {
        "title": "تقرير رسمي عن التعليم الرقمي",
        "type": "حقيقي",
        "img": "https://images.unsplash.com/photo-1588072432836-e10032774350"
    }
]

# =========================
# Session
# =========================
if "responses" not in st.session_state:
    st.session_state.responses = []

# =========================
# Sidebar
# =========================
mode = st.sidebar.radio("الدخول:", ["👥 الجمهور", "🔬 الباحث"])

st.sidebar.markdown("---")
st.sidebar.info("منصة بحثية لدراسة سلوك الجمهور تجاه الأخبار")

# =========================
# 👥 واجهة الجمهور (بدون نتائج)
# =========================
if mode == "👥 الجمهور":

    st.title("📰 الأخبار التفاعلية")

    st.info("اختر تفاعلك مع الأخبار (بدون عرض أي نتائج)")

    for i, news in enumerate(news_data):

        st.markdown(f"""
        <div class="card">
            <h3>{news['title']}</h3>
            <img src="{news['img']}" width="100%">
        </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("✔ أصدق", key=f"a{i}"):
                st.session_state.responses.append({
                    "news": news["title"],
                    "action": "تصديق",
                    "type": news["type"]
                })

        with col2:
            if st.button("🔁 أشارك", key=f"b{i}"):
                st.session_state.responses.append({
                    "news": news["title"],
                    "action": "مشاركة",
                    "type": news["type"]
                })

        with col3:
            if st.button("🔎 أتحقق", key=f"c{i}"):
                st.session_state.responses.append({
                    "news": news["title"],
                    "action": "تحقق",
                    "type": news["type"]
                })

    st.success("تم تسجيل استجاباتك بنجاح")

# =========================
# 🔬 واجهة الباحث (باسورد)
# =========================
elif mode == "🔬 الباحث":

    password = st.text_input("أدخل كلمة المرور:", type="password")

    if password != "1234":
        st.warning("غير مصرح بالدخول")
        st.stop()

    st.success("تم الدخول كـ باحث")

    if len(st.session_state.responses) == 0:
        st.warning("لا توجد بيانات بعد")
        st.stop()

    df = pd.DataFrame(st.session_state.responses)

    st.title("📊 التحليل الإحصائي")

    # =========================
    # تحليل كاي تربيع
    # =========================
    table = pd.crosstab(df["action"], df["type"])
    chi2, p, _, _ = chi2_contingency(table)

    st.markdown("### 📌 جدول التفاعل")
    st.dataframe(table)

    st.markdown("### 📊 كاي تربيع")
    st.write("Chi-square:", round(chi2,3))
    st.write("P-value:", round(p,4))

    # =========================
    # Visualization
    # =========================
    st.markdown("### 📈 التحليل البصري")

    fig = px.histogram(df, x="action", color="type", barmode="group")
    st.plotly_chart(fig, use_container_width=True)

    # =========================
    # تفسير إعلامي أكاديمي
    # =========================
    st.markdown("## 🧠 التفسير الإعلامي الأكاديمي")

    st.markdown(f"""
    <div class="card">

تشير النتائج إلى وجود علاقة ذات دلالة إحصائية بين نوع الخبر وسلوك الجمهور.

بلغت قيمة كاي تربيع ({chi2:.2f}) ومستوى الدلالة ({p:.4f})،
مما يدل على تأثير طبيعة الخبر (حقيقي / زائف) على قرارات التفاعل.

من منظور نظريات الإعلام الحديثة، يمكن تفسير هذه النتائج في ضوء:
- نظرية التأطير الإعلامي
- نظرية الاعتماد على وسائل الإعلام
- دراسات الأخبار الزائفة

حيث يتضح أن الجمهور لا يتفاعل بشكل عشوائي،
بل يتأثر بمستوى المصداقية والإدراك النقدي للمحتوى الإعلامي.

كما تشير النتائج إلى أن الأخبار الزائفة ما زالت تمتلك قدرة على التأثير،
خاصة في غياب عمليات التحقق قبل التفاعل.

    </div>
    """, unsafe_allow_html=True)

    # =========================
    # مؤشرات
    # =========================
    st.markdown("### 📊 مؤشرات سريعة")

    col1, col2, col3 = st.columns(3)

    col1.metric("إجمالي التفاعلات", len(df))
    col2.metric("التصديق", len(df[df["action"]=="تصديق"]))
    col3.metric("التحقق", len(df[df["action"]=="تحقق"]))