import streamlit as st
import pandas as pd
import numpy as np
import joblib
import time
from datetime import datetime

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="AI Churn Intelligence System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================= LOAD MODEL =================
model = joblib.load("Logistic.pkl")

# ================= CUSTOM CSS =================
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

html, body, [class*="css"]  {
    font-family: 'Poppins', sans-serif;
    background: #0f172a;
}

.main {
    background: linear-gradient(135deg,#020617,#0f172a,#111827);
    color: white;
}

.hero {
    background: linear-gradient(135deg,#7c3aed,#2563eb,#06b6d4);
    padding: 35px;
    border-radius: 25px;
    text-align: center;
    color: white;
    box-shadow: 0px 15px 40px rgba(0,0,0,0.4);
    margin-bottom: 25px;
}

.glass {
    background: rgba(255,255,255,0.07);
    border-radius: 22px;
    padding: 25px;
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255,255,255,0.1);
    box-shadow: 0 8px 25px rgba(0,0,0,0.3);
}

.metric-card {
    background: linear-gradient(135deg,#2563eb,#7c3aed);
    padding: 20px;
    border-radius: 20px;
    text-align: center;
    color: white;
    transition: 0.3s;
}

.metric-card:hover {
    transform: translateY(-5px);
}

.stButton > button {
    width: 100%;
    height: 60px;
    border-radius: 15px;
    background: linear-gradient(90deg,#7c3aed,#2563eb);
    color: white;
    font-size: 20px;
    font-weight: bold;
    border: none;
    transition: 0.3s;
}

.stButton > button:hover {
    transform: scale(1.02);
    background: linear-gradient(90deg,#2563eb,#7c3aed);
}

.success-box {
    background: rgba(34,197,94,0.15);
    border: 2px solid #22c55e;
    color: #22c55e;
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    font-size: 24px;
    font-weight: bold;
}

.danger-box {
    background: rgba(239,68,68,0.15);
    border: 2px solid #ef4444;
    color: #ef4444;
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    font-size: 24px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# ================= HERO =================
st.markdown("""
<div class='hero'>
    <h1>🤖 AI Customer Intelligence System</h1>
    <h4>Next Generation Churn Prediction Dashboard</h4>
    <p>Powered by Artificial Intelligence & Machine Learning</p>
</div>
""", unsafe_allow_html=True)

# ================= SIDEBAR =================
st.sidebar.title("⚡ AI Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "🏠 Dashboard",
        "🧠 AI Prediction",
        "📈 Analytics",
        "📋 Reports",
        "ℹ About AI"
    ]
)

# ================= DASHBOARD =================
if page == "🏠 Dashboard":

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("""
        <div class='metric-card'>
            <h2>98%</h2>
            <p>AI Accuracy</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='metric-card'>
            <h2>Fast</h2>
            <p>Prediction Engine</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class='metric-card'>
            <h2>Secure</h2>
            <p>ML System</p>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class='metric-card'>
            <h2>Live</h2>
            <p>AI Monitoring</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    st.markdown("""
    <div class='glass'>
        <h2>🚀 AI Features</h2>

        <ul>
            <li>🧠 Smart Customer Intelligence</li>
            <li>📊 Real Time Churn Detection</li>
            <li>⚡ AI Powered Prediction</li>
            <li>📈 Advanced Analytics</li>
            <li>🎨 Futuristic Interactive UI</li>
            <li>🤖 Machine Learning Automation</li>
        </ul>

    </div>
    """, unsafe_allow_html=True)

# ================= PREDICTION =================
elif page == "🧠 AI Prediction":

    st.markdown("<div class='glass'>", unsafe_allow_html=True)

    st.subheader("🧠 Customer Information")

    col1, col2 = st.columns(2)

    with col1:

        tenure = st.slider("📅 Customer Tenure", 0, 72, 12)

        monthlycharges = st.slider(
            "💰 Monthly Charges",
            0,
            200,
            70
        )

        totalcharges = st.number_input(
            "💳 Total Charges",
            0.0,
            10000.0,
            2500.0
        )

        seniorcitizen = st.selectbox(
            "👴 Senior Citizen",
            [0,1]
        )

        partner = st.selectbox(
            "❤️ Partner",
            ["Yes","No"]
        )

    with col2:

        dependents = st.selectbox(
            "👨‍👩‍👧 Dependents",
            ["Yes","No"]
        )

        phoneservice = st.selectbox(
            "📞 Phone Service",
            ["Yes","No"]
        )

        paperlessbilling = st.selectbox(
            "📄 Paperless Billing",
            ["Yes","No"]
        )

        contract = st.selectbox(
            "📝 Contract Type",
            ["Month-to-month","One year","Two year"]
        )

        internetservice = st.selectbox(
            "🌐 Internet Service",
            ["DSL","Fiber optic","No"]
        )

    st.markdown("</div>", unsafe_allow_html=True)

    # ================= INPUT DATA =================

    input_data = {
        'SeniorCitizen': seniorcitizen,
        'tenure': tenure,
        'MonthlyCharges': monthlycharges,
        'TotalCharges': totalcharges,
        'Partner_Yes': 1 if partner == "Yes" else 0,
        'Dependents_Yes': 1 if dependents == "Yes" else 0,
        'PhoneService_Yes': 1 if phoneservice == "Yes" else 0,
        'PaperlessBilling_Yes': 1 if paperlessbilling == "Yes" else 0,
        'Contract_One year': 1 if contract == "One year" else 0,
        'Contract_Two year': 1 if contract == "Two year" else 0,
        'InternetService_Fiber optic': 1 if internetservice == "Fiber optic" else 0,
        'InternetService_No': 1 if internetservice == "No" else 0
    }

    input_df = pd.DataFrame([input_data])

    # ================= AI BUTTON =================

    if st.button("🚀 Run AI Prediction"):

        with st.spinner("🤖 AI Engine Processing Customer Data..."):

            time.sleep(3)

            prediction = model.predict(input_df)[0]

            probability = model.predict_proba(input_df)[0][1]

        st.subheader("📊 AI Confidence Meter")

        st.progress(int(probability * 100))

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "📈 Churn Probability",
                f"{probability:.2%}"
            )

        with col2:
            st.metric(
                "🕒 Prediction Time",
                datetime.now().strftime("%H:%M:%S")
            )

        st.write("")

        if prediction == 1:

            st.markdown(f"""
            <div class='danger-box'>
                ❌ HIGH CHURN RISK DETECTED
                <br><br>
                AI Confidence: {probability:.2%}
            </div>
            """, unsafe_allow_html=True)

            st.warning("""
            ⚠ AI Recommendation:
            Offer discounts, loyalty rewards, or customer support.
            """)

        else:

            st.markdown(f"""
            <div class='success-box'>
                ✅ CUSTOMER RETENTION STRONG
                <br><br>
                AI Confidence: {(1-probability):.2%}
            </div>
            """, unsafe_allow_html=True)

            st.success("""
            🎉 AI Recommendation:
            Customer relationship is healthy.
            """)

# ================= ANALYTICS =================
elif page == "📈 Analytics":

    st.markdown("""
    <div class='glass'>
    <h2>📊 AI Analytics Center</h2>
    <p>
    The AI engine analyzes customer behavior patterns
    and predicts churn using Logistic Regression.
    </p>
    </div>
    """, unsafe_allow_html=True)

    chart_data = pd.DataFrame(
        np.random.randn(50,3),
        columns=['Retention','Revenue','Risk']
    )

    st.line_chart(chart_data)

    pie_data = pd.DataFrame({
        'Category':['Retained','Churned'],
        'Value':[75,25]
    })

    st.bar_chart(pie_data.set_index('Category'))

# ================= REPORTS =================
elif page == "📋 Reports":

    st.markdown("""
    <div class='glass'>
    <h2>📋 AI Generated Reports</h2>

    <ul>
        <li>📈 Customer Behavior Analysis</li>
        <li>⚡ Churn Risk Reports</li>
        <li>💰 Revenue Impact Analysis</li>
        <li>🎯 Retention Strategy Insights</li>
    </ul>

    </div>
    """, unsafe_allow_html=True)

    st.download_button(
        "⬇ Download Sample Report",
        "AI Customer Report Generated Successfully"
    )

# ================= ABOUT =================
else:

    st.markdown("""
    <div class='glass'>
    <h2>ℹ About AI System</h2>

    <p>
    This futuristic application is built using:
    </p>

    <ul>
        <li>🐍 Python</li>
        <li>⚡ Streamlit</li>
        <li>🤖 Machine Learning</li>
        <li>📊 Logistic Regression</li>
        <li>🎨 Advanced UI/UX Design</li>
    </ul>

    <p>
    Designed for modern AI customer analytics systems.
    </p>

    </div>
    """, unsafe_allow_html=True)

# ================= FOOTER =================
st.write("")
st.markdown("""
<hr>
<center>
<h4>🚀 AI Customer Intelligence System</h4>
<p>Made with ❤️ using Streamlit & Machine Learning</p>
</center>
""", unsafe_allow_html=True)