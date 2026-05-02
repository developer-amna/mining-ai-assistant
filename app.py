import streamlit as st
from groq import Groq
from fpdf import FPDF
import matplotlib.pyplot as plt
from dotenv import load_dotenv
import os


load_dotenv()

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Mining AI Assistant",
    page_icon="⛏️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# CUSTOM CSS
# =========================
st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {background: transparent !important;}

.stApp {
    background-color: #0b1220;
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #070d18;
}

/* GOLD BUTTONS */
.stButton > button {
    background-color: #FFD700 !important;
    color: black !important;
    border-radius: 10px;
    font-weight: bold;
    width: 100% !important;
    height: 45px;
    border: none;
}

.stButton > button:hover {
    background-color: #ffdf4d !important;
    color: black !important;
}

/* TITLE */
.gold-title {
    font-size: 46px;
    font-weight: 900;
    text-align: center;
    color: #FFD700 !important;
    text-shadow: 0 0 12px rgba(255, 215, 0, 0.8);
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #cbd5e1;
    margin-bottom: 15px;
}

/* FIX LAYOUT STABILITY */
.block-container {
    padding-top: 1rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
    max-width: 100% !important;
}

.stNumberInput {
    width: 100% !important;
}
</style>
""", unsafe_allow_html=True)

# =========================
# API
# =========================
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("GROQ_API_KEY missing in Secrets")
    st.stop()

client = Groq(api_key=api_key)

# =========================
# HEADER
# =========================
st.markdown('<div class="gold-title">⛏️ Mining AI Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Smart Safety • Maintenance • Production • Training Dashboard</div>', unsafe_allow_html=True)

st.markdown("---")

# =========================
# SIDEBAR
# =========================
option = st.sidebar.radio(
    "📌 Select Module",
    ["🦺 Safety Checklist", "⚙️ Maintenance Planner", "📊 Production Report", "🎓 Training Material"]
)

# =========================
# SAFETY CHECKLIST
# =========================
if option == "🦺 Safety Checklist":

    st.subheader("🦺 Safety Checklist Generator")

    mine_type = st.selectbox("Mine Type", ["Coal", "Gold", "Copper"])
    shift = st.selectbox("Shift", ["Day", "Night"])

    if st.button("Generate Checklist"):

        with st.spinner("Generating..."):

            prompt = f"Generate safety checklist for {mine_type} mining during {shift} shift."

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}]
            )

            st.info(response.choices[0].message.content)

# =========================
# MAINTENANCE
# =========================
elif option == "⚙️ Maintenance Planner":

    st.subheader("⚙️ Maintenance Planner")

    machine = st.text_input("Enter Machine Name")

    if st.button("Generate Plan"):

        if machine:

            with st.spinner("Generating..."):

                prompt = f"Create maintenance plan for mining machine: {machine}"

                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[{"role": "user", "content": prompt}]
                )

                st.success(response.choices[0].message.content)

# =========================
# PRODUCTION REPORT (STABLE FIX)
# =========================
elif option == "📊 Production Report":

    st.subheader("📊 Production Report Generator")

    # stable form (NO JUMPING)
    with st.form("production_form"):

        prod = st.number_input("Daily Production (tons)", min_value=0, step=1)
        work = st.number_input("Number of Workers", min_value=0, step=1)
        hrs = st.number_input("Working Hours", min_value=0, step=1)

        submitted = st.form_submit_button("Generate Report")

    if submitted:

        with st.spinner("Analyzing..."):

            prompt = f"""
            Generate mining production report:

            Production: {prod}
            Workers: {work}
            Hours: {hrs}
            """

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}]
            )

            result_text = response.choices[0].message.content

        st.markdown("---")
        st.info(result_text)

        # graph stable
        st.markdown("### 📈 Production Analytics Dashboard")

        fig, ax = plt.subplots(figsize=(8, 4))
        ax.bar(["Production", "Workers", "Hours"], [prod, work, hrs])
        st.pyplot(fig)

        # PDF
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        for line in result_text.split("\n"):
            pdf.multi_cell(0, 10, txt=line.encode("latin-1", "ignore").decode("latin-1"))

        pdf_bytes = pdf.output(dest="S").encode("latin-1")

        st.download_button(
            "📥 Download PDF Report",
            data=pdf_bytes,
            file_name="production_report.pdf",
            mime="application/pdf"
        )

# =========================
# TRAINING MATERIAL
# =========================
elif option == "🎓 Training Material":

    st.subheader("🎓 Training Material Generator")

    topic = st.text_input("Enter Training Topic")

    if st.button("Generate Material"):

        if topic:

            with st.spinner("Generating..."):

                prompt = f"Create mining training material on: {topic}"

                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[{"role": "user", "content": prompt}]
                )

                st.write(response.choices[0].message.content)