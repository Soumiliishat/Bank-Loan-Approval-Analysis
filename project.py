import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


# ===============================
# PAGE CONFIG
# ===============================
st.set_page_config(
    page_title="Premium Loan Dashboard",
    page_icon="🏦",
    layout="wide"
)

# ===============================
# PREMIUM CSS (Same Style As Screenshot)
# ===============================
st.markdown("""
<style>

.stApp {
    background: linear-gradient(-45deg,#020617,#0f172a,#1e293b,#0c4a6e,#020617);
    background-size: 400% 400%;
    animation: gradientBG 18s ease infinite;
    color: white;
}

@keyframes gradientBG {
    0% {background-position:0% 50%}
    50% {background-position:100% 50%}
    100% {background-position:0% 50%}
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#020617,#0f172a);
    border-right: 1px solid rgba(255,255,255,0.1);
}

h1, h2, h3 {
    background: linear-gradient(45deg,#38bdf8,#818cf8,#c084fc,#f472b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

[data-testid="stMetric"] {
    background: rgba(255,255,255,0.06);
    padding: 18px;
    border-radius: 18px;
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: 0px 0px 20px rgba(14,165,233,0.25);
}

.card {
    background: rgba(255,255,255,0.05);
    padding: 25px;
    border-radius: 20px;
    backdrop-filter: blur(18px);
    box-shadow: 0px 0px 25px rgba(56,189,248,0.2);
    border: 1px solid rgba(255,255,255,0.08);
    margin-bottom: 20px;
}

</style>
""", unsafe_allow_html=True)

# ===============================
# LOAD DATA
# ===============================
@st.cache_data
def load_data():
    return pd.read_csv("train.csv")

try:
    df = load_data()
except:
    st.error("train.csv not found")
    st.stop()

# ===============================
# SIDEBAR NAVIGATION
# ===============================
st.sidebar.title("🏦 Loan Dashboard")

page = st.sidebar.radio(
    "Navigation",
    ["🏠 Dashboard", "🔍 Smart Analysis","📊 Insights", "📂 Data"]
)

# ===============================
# DASHBOARD PAGE
# ===============================
if page == "🏠 Dashboard":

    st.title("🏦 Bank Loan Approval Analysis")

    total_apps = len(df)
    approval_rate = (df["Loan_Status"] == "Y").mean() * 100
    avg_income = df["ApplicantIncome"].mean()
    avg_loan = df["LoanAmount"].mean()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Applications", total_apps)
    c2.metric("Approval Rate", f"{approval_rate:.2f}%")
    c3.metric("Avg Income", f"{avg_income:.0f}")
    c4.metric("Avg Loan Amount", f"{avg_loan:.0f}")

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📊 Loan Status Distribution")

    fig = plt.figure()
    sns.countplot(x="Loan_Status", data=df)
    st.pyplot(fig)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("💰 Income vs Loan Amount")

    fig = plt.figure()
    sns.scatterplot(
        x="ApplicantIncome",
        y="LoanAmount",
        hue="Loan_Status",
        data=df
    )
    st.pyplot(fig)
    st.markdown('</div>', unsafe_allow_html=True)

# ===============================
# SMART ANALYSIS PAGE
# ===============================
elif page == "🔍 Smart Analysis":

    st.title("🔍 Smart Loan Analysis")

    st.markdown("### Enter Applicant Details")

    col1, col2 = st.columns(2)

    with col1:
        applicant_income = st.number_input("Applicant Income", 0, 100000, 5000)
        loan_amount = st.number_input("Loan Amount", 0, 2000, 150)
        loan_term = st.selectbox("Loan Term (Months)", [360,180,120,84,60,36])

    with col2:
        co_income = st.number_input("Coapplicant Income", 0, 100000, 0)
        credit_history = st.selectbox("Credit History", [1,0])
        property_area = st.selectbox("Property Area", ["Urban","Semiurban","Rural"])



    # ===============================
    # ANALYSIS BUTTON
    # ===============================
    if st.button("🚀 Analyze Loan"):

        score = 0

        # Rule-Based Scoring System
        if credit_history == 1:
            score += 40

        if applicant_income > 6000:
            score += 25
        elif applicant_income > 4000:
            score += 15

        if co_income > 2000:
            score += 10

        if loan_amount < 200:
            score += 10

        if property_area == "Urban":
            score += 10
        elif property_area == "Semiurban":
            score += 5

        # Final Decision
        if score >= 70:
            decision = "✅ Loan Approved"
            color = "#22c55e"
        elif score >= 50:
            decision = "⚠️ Further Review Required"
            color = "#facc15"
        else:
            decision = "❌ Loan Rejected"
            color = "#ef4444"

        st.markdown(f"""
        <div class="result-card">
            <h2>Eligibility Score: {score}%</h2>
            <h1 style="color:{color};">{decision}</h1>
        </div>
        """, unsafe_allow_html=True)



# ===============================
# INSIGHTS PAGE
# ===============================
elif page == "📊 Insights":

    st.title("📊 Loan Insights")

    tab1, tab2, tab3 = st.tabs(
        ["Credit Impact", "Income Distribution", "Correlation"]
    )

    with tab1:
        fig = plt.figure()
        sns.countplot(x="Credit_History", hue="Loan_Status", data=df)
        st.pyplot(fig)

    with tab2:
        fig = plt.figure()
        sns.histplot(df["ApplicantIncome"], kde=True)
        st.pyplot(fig)

    with tab3:
        numeric_df = df.select_dtypes(include=np.number)
        fig = plt.figure(figsize=(10,6))
        sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
        st.pyplot(fig)

# ===============================
# DATA PAGE
# ===============================
elif page == "📂 Data":

    st.title("📂 Dataset Preview")
    st.dataframe(df.head())
    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])
    st.write("Missing Values:")
    st.dataframe(df.isnull().sum())