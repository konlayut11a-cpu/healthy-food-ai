import streamlit as st

st.set_page_config(page_title="Healthy Food AI", page_icon="🥗", layout="centered")

st.markdown("""
<style>
.main {background: #f6faf7;}
.hero {background: linear-gradient(120deg,#164e3b,#267653); padding: 28px; border-radius: 18px; color: white;}
.hero h1 {color:white; margin-bottom:4px;}
.small-note {color:#64748b;font-size:0.85rem;}
div[data-testid="stMetric"] {background:white;padding:14px;border-radius:12px;border:1px solid #e5eee8;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>🥗 HEALTHY FOOD AI</h1><div>ระบบคำนวณและจัดสัดส่วนอาหารเพื่อสุขภาพ</div><p>คำนวณพลังงาน • วิเคราะห์สารอาหาร • วางแผนมื้ออาหาร</p></div>', unsafe_allow_html=True)
st.write("กรอกข้อมูลด้านล่างเพื่อรับค่าประมาณพลังงานและสัดส่วนสารอาหารประจำวัน")

with st.form("nutrition_form"):
    c1, c2 = st.columns(2)
    with c1:
        age = st.number_input("อายุ (ปี)", min_value=18, max_value=100, value=20)
        sex = st.selectbox("เพศสำหรับสมการ", ["ชาย", "หญิง"])
        weight = st.number_input("น้ำหนัก (กก.)", min_value=20.0, max_value=300.0, value=65.0, step=0.5)
    with c2:
        height = st.number_input("ส่วนสูง (ซม.)", min_value=120.0, max_value=230.0, value=170.0, step=0.5)
        activity_label = st.selectbox("ระดับกิจกรรม", [
            "ไม่ค่อยออกกำลังกาย", "เบา (1–3 วัน/สัปดาห์)",
            "ปานกลาง (3–5 วัน/สัปดาห์)", "หนัก (6–7 วัน/สัปดาห์)", "หนักมาก"
        ])
        goal = st.selectbox("เป้าหมาย", ["รักษาน้ำหนัก", "ลดน้ำหนัก", "เพิ่มน้ำหนัก"])
    submitted = st.form_submit_button("คำนวณและวิเคราะห์", use_container_width=True)

activity_factors = {
    "ไม่ค่อยออกกำลังกาย": 1.2,
    "เบา (1–3 วัน/สัปดาห์)": 1.375,
    "ปานกลาง (3–5 วัน/สัปดาห์)": 1.55,
    "หนัก (6–7 วัน/สัปดาห์)": 1.725,
    "หนักมาก": 1.9
}

if submitted:
    h_m = height / 100
    bmi = weight / (h_m ** 2)
    # Mifflin-St Jeor equation; adult estimate only
    bmr = 10 * weight + 6.25 * height - 5 * age + (5 if sex == "ชาย" else -161)
    tdee = bmr * activity_factors[activity_label]
    # Gentle illustrative adjustment, not a prescription
    target = tdee + {"รักษาน้ำหนัก": 0, "ลดน้ำหนัก": -300, "เพิ่มน้ำหนัก": 250}[goal]
    target = max(1200, target)

    carb_g = target * 0.50 / 4
    protein_g = target * 0.20 / 4
    fat_g = target * 0.30 / 9

    if bmi < 18.5:
        bmi_text = "น้ำหนักน้อย"
    elif bmi < 23:
        bmi_text = "อยู่ในเกณฑ์ปกติ (เกณฑ์เอเชีย)"
    elif bmi < 25:
        bmi_text = "น้ำหนักเกิน"
    elif bmi < 30:
        bmi_text = "อ้วนระดับ 1"
    else:
        bmi_text = "อ้วนระดับ 2"

    st.divider()
    st.header("ผลการคำนวณ")
    a, b, c = st.columns(3)
    a.metric("BMI", f"{bmi:.1f}", bmi_text)
    b.metric("BMR", f"{bmr:,.0f} kcal")
    c.metric("TDEE", f"{tdee:,.0f} kcal")
    st.metric("พลังงานเป้าหมายโดยประมาณ", f"{target:,.0f} kcal/วัน", goal)

    st.subheader("สัดส่วนสารอาหารต่อวัน")
    macros = {
        "คาร์โบไฮเดรต": (carb_g, 50),
        "โปรตีน": (protein_g, 20),
        "ไขมัน": (fat_g, 30)
    }
    for name, (grams, pct) in macros.items():
        st.write(f"**{name}: {grams:.0f} กรัม ({pct}%)**")
        st.progress(pct)

    st.subheader("ตัวอย่างการเลือกอาหาร")
    food_cols = st.columns(3)
    food_cols[0].markdown("**คาร์โบไฮเดรต**\n\n- ข้าวกล้อง\n- มันเทศ\n- ขนมปังโฮลวีต")
    food_cols[1].markdown("**โปรตีน**\n\n- ปลา\n- ไข่\n- เต้าหู้\n- เนื้อไก่ไม่ติดหนัง")
    food_cols[2].markdown("**ไขมันไม่อิ่มตัว**\n\n- ถั่วไม่เค็ม\n- อะโวคาโด\n- น้ำมันพืช")

    st.info("แนวทางแบ่งพลังงานตัวอย่าง: มื้อเช้า 25% • มื้อกลางวัน 35% • มื้อเย็น 30% • ของว่าง 10%")
    st.caption("ตัวเลขเป็นค่าประมาณจากสมการสำหรับผู้ใหญ่ ไม่ใช่การวินิจฉัยหรือคำสั่งรักษา BMI เป็นเพียงเครื่องมือคัดกรองเบื้องต้น")

st.divider()
st.subheader("เกี่ยวกับโครงงาน")
st.write("ต้นแบบระบบคำนวณพลังงานและจัดสัดส่วนสารอาหารเพื่อสนับสนุนการเรียนรู้ด้านโภชนาการ สามารถพัฒนาต่อด้วยฐานข้อมูลอาหารไทย ระบบบันทึกมื้ออาหาร และโมเดล AI วิเคราะห์ภาพอาหาร")
st.caption("HEALTHY FOOD AI • Educational Prototype")
