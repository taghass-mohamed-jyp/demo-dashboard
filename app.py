import streamlit as st
import pandas as pd
from google import genai

st.set_page_config(page_title="نموذج لوحة تحكم ذكية", page_icon="📊", layout="centered")

st.title("📊 لوحة التحكم الذكية للأعمال")
st.caption("نموذج عرض تفاعلي (Portfolio Demo) - متابعة المبيعات، المصاريف، والمخزون")

# بيانات تجريبية مضمونة لعرض قدرات اللوحة للعملاء
data = {
    "التاريخ": list(("01/12/2026", "02/12/2026", "03/12/2026", "04/12/2026", "05/12/2026", "06/12/2026")),
    "المبيعات": list((4500, 5200, 4800, 6100, 5900, 6800)),
    "المصاريف": list((2800, 3100, 2900, 3400, 3200, 3500)),
    "المخزون_المتبقي": list((85, 72, 60, 48, 34, 18))
}
df = pd.DataFrame(data)
df["صافي_الربح"] = df["المبيعات"] - df["المصاريف"]

# فلتر تفاعلي يسمح للعميل باختيار اليوم لمعاينة التفاصيل
selected_date = st.selectbox("📅 اختر التاريخ لمعاينة مؤشرات اليوم:", df["التاريخ"].tolist(), index=len(df)-1)
row = df[df["التاريخ"] == selected_date].iloc[0]

# تنبيه ذكي للمخزون
if row["المخزون_المتبقي"] <= 20:
    st.warning(f"⚠️ تنبيه المخزون: الكمية المتبقية منخفضة ({row['المخزون_المتبقي']} وحدة فقط) — يُنصح بإعادة الطلب!")
else:
    st.success(f"✅ مستوى المخزون آمن ليوم {selected_date}")

# بطاقات المؤشرات الرئيسية (KPIs)
st.subheader(f"📈 ملخص الأداء ليوم {selected_date}")
c1, c2 = st.columns(2)
c1.metric("💰 إجمالي المبيعات", f"{row['المبيعات']} درهم")
c2.metric("🧾 المصاريف التشغيلية", f"{row['المصاريف']} درهم")

c3, c4 = st.columns(2)
c3.metric("✨ صافي الربح", f"{row['صافي_الربح']} درهم", f"{round((row['صافي_الربح']/row['المبيعات'])*100, 1)}% هامش ربح")
c4.metric("📦 المخزون المتبقي", f"{row['المخزون_المتبقي']} وحدة")

# رسوم بيانية تفاعلية
st.subheader("📊 مقارنة المبيعات والمصاريف والأرباح")
chart_data = df.set_index("التاريخ")[["المبيعات", "المصاريف", "صافي_الربح"]]
st.bar_chart(chart_data)

# جدول البيانات القابل للعرض
with st.expander("📋 عرض سجل البيانات الكامل"):
    st.dataframe(df, use_container_width=True)

# المستشار الذكي (Gemini)
st.subheader("🤖 المستشار الذكي للأعمال (Gemini AI)")
if st.button("تحليل الأداء واقتراح خطة لزيادة الربح"):
    with st.spinner("جاري تحليل الأرقام بالذكاء الاصطناعي..."):
        client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
        prompt = (
            f"أجب باللغة العربية الفصحى المبسطة في 3 نقاط قصيرة. "
            f"بصفتك مستشار أعمال، حلل أداء يوم {selected_date}: "
            f"المبيعات {row['المبيعات']} درهم، المصاريف {row['المصاريف']} درهم، صافي الربح {row['صافي_الربح']} درهم، والمخزون المتبقي {row['المخزون_المتبقي']} وحدة."
        )
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )
        st.info(response.text)
