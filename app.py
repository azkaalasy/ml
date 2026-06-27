import streamlit as st
import pickle

import pandas as pd
import numpy as np

FEATURES = [
    'Marital Status',
    'Application mode',
    'Application order',
    'Course',
    'Daytime/evening attendance',
    'Previous qualification',
    'Previous qualification (grade)',
    'Nacionality',
    "Mother's qualification",
    "Father's qualification",
    "Mother's occupation",
    "Father's occupation",
    'Admission grade',
    'Displaced',
    'Educational special needs',
    'Debtor',
    'Tuition fees up to date',
    'Gender',
    'Scholarship holder',
    'Age at enrollment',
    'International',
    'Curricular units 1st sem (credited)',
    'Curricular units 1st sem (enrolled)',
    'Curricular units 1st sem (evaluations)',
    'Curricular units 1st sem (approved)',
    'Curricular units 1st sem (grade)',
    'Curricular units 1st sem (without evaluations)',
    'Curricular units 2nd sem (credited)',
    'Curricular units 2nd sem (enrolled)',
    'Curricular units 2nd sem (evaluations)',
    'Curricular units 2nd sem (approved)',
    'Curricular units 2nd sem (grade)',
    'Curricular units 2nd sem (without evaluations)',
    'Unemployment rate',
    'Inflation rate',
    'GDP'
]

# ===============================
# LOAD MODEL
# ===============================
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

# ===============================
# PAGE CONFIG
# ===============================
st.set_page_config(
    page_title="Academic Success Prediction",
    page_icon="🎓",
    layout="wide"
)
st.markdown("""
<style>

/* Background utama */
.stApp{
    background:#F8FAFC;
}

/* Sidebar */
[data-testid="stSidebar"]{
    background:linear-gradient(180deg,#F8FAFC,#0D47A1);
}

/* Semua teks di sidebar */
[data-testid="stSidebar"] *{
    color:white !important;
}

/* Semua teks di halaman utama */
.main *{
    color:#0D47A1 !important;
    
}
/* Warna tulisan pada markdown/list */
ul li,
ol li,
li,
p,
span {
    color: #212121 !important;
    background: transparent !important;
}

/* Judul */
h1,h2,h3{
    color:#0D47A1 !important;
}

/* Metric */
[data-testid="metric-container"]{
    background:white;
    border-radius:10px;
    padding:15px;
}

</style>
""", unsafe_allow_html=True)

# ===============================
# SIDEBAR
# ===============================
st.sidebar.image("assets/Logo_UAG.png", width=220)

st.sidebar.markdown("## 🎓 Academic Success")
st.sidebar.caption("Decision Tree Classification")

st.sidebar.markdown("---")
menu = st.sidebar.radio(
    "📋 Menu",
    [
        "🏠 Home",
        "🤖 Prediction",
        "📊 Model Performance",
        "👨‍💻 About"
    ]
)

# ===============================
# HOME
# ===============================
if menu == "🏠 Home":

    st.title("🤖 Student Academic Success Prediction")
    st.markdown("""
    ### 🎓 Predict Students Dropout and Academic Success

    Aplikasi ini menggunakan algoritma **Decision Tree** untuk memprediksi
    apakah seorang mahasiswa akan:

    - 🔴 Dropout
    - 🟡 Enrolled
    - 🟢 Graduate

    Silakan pilih menu **Prediction** untuk mencoba prediksi.
    """)
    st.caption("Masukkan data mahasiswa untuk memprediksi status akademik.")

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.info("""
### 📚 Informasi Project

- Model : Decision Tree
- Accuracy : **74.35%**
- Dataset : Predict Students Dropout and Academic Success
- Total Feature : **36**
- Target :
  - Dropout
  - Enrolled
  - Graduate
""")

    with col2:
        st.success("""
### ✅ Model Terbaik

Decision Tree memperoleh akurasi tertinggi dibandingkan model lain.

| Model | Accuracy |
|--------|----------|
| Decision Tree | **74.35%** |
| Logistic Regression + PCA | 71.30% |
| KNN | 70.73% |
""")


# ===============================
# PREDICTION
# ===============================
elif menu == "🤖 Prediction":

    st.title("🤖 Academic Success Prediction")

    st.write("Masukkan data mahasiswa.")

    col1, col2 = st.columns(2)

    values = []

    for feature in FEATURES:
        st.markdown("---")
        # ===========================
        # PERSONAL INFORMATION
        # ===========================
        if feature == "Marital Status":
            st.subheader("👤 Personal Information")

        # ===========================
        # ACADEMIC INFORMATION
        # ===========================
        if feature == "Application mode":
            st.subheader("🎓 Academic Information")

        # ===========================
        # FINANCIAL INFORMATION
        # ===========================
        if feature == "Debtor":
            st.subheader("💰 Financial Information")

        # ===========================
        # SEMESTER 1
        # ===========================
        if feature == "Curricular units 1st sem (credited)":
            st.subheader("📚 Semester 1")

        # ===========================
        # SEMESTER 2
        # ===========================
        if feature == "Curricular units 2nd sem (credited)":
            st.subheader("📖 Semester 2")

        # ===========================
        # ECONOMIC INDICATORS
        # ===========================
        if feature == "Unemployment rate":
            st.subheader("📈 Economic Indicators")
        # Gender
        if feature == "Gender":
            value = st.selectbox(
                "Gender",
                ["Female", "Male"]
            )
            value = 0 if value == "Female" else 1

        # Debtor
        elif feature == "Debtor":
            value = st.selectbox(
                "Debtor",
                ["No", "Yes"]
            )
            value = 0 if value == "No" else 1

        # Scholarship
        elif feature == "Scholarship holder":
            value = st.selectbox(
                "Scholarship Holder",
                ["No", "Yes"]
            )
            value = 0 if value == "No" else 1

        # Tuition Fees
        elif feature == "Tuition fees up to date":
            value = st.selectbox(
                "Tuition Fees Up To Date",
                ["No", "Yes"]
            )
            value = 0 if value == "No" else 1

        # International
        elif feature == "International":
            value = st.selectbox(
                "International Student",
                ["No", "Yes"]
            )
            value = 0 if value == "No" else 1

        # Displaced
        elif feature == "Displaced":
            value = st.selectbox(
                "Displaced",
                ["No", "Yes"]
            )
            value = 0 if value == "No" else 1

        # Educational Special Needs
        elif feature == "Educational special needs":
            value = st.selectbox(
                "Educational Special Needs",
                ["No", "Yes"]
            )
            value = 0 if value == "No" else 1

        else:
            value = st.number_input(
                feature,
                value=0,
                step=1
            )

        values.append(value)

    if st.button("🔍 Predict"):

        data = pd.DataFrame([values], columns=FEATURES)

        data = scaler.transform(data)

        prediction = model.predict(data)[0]

        if prediction == 0:

            st.error("""
        # 🔴 DROPOUT

        Mahasiswa diprediksi berpotensi **Dropout**.
        """)

        elif prediction == 1:

            st.warning("""
        # 🟡 ENROLLED

        Mahasiswa diprediksi masih berstatus **Enrolled**.
        """)

        else:

            st.success("""
        # 🟢 GRADUATE

        Selamat!

        Mahasiswa diprediksi akan **Graduate**.
        """)

        st.balloons()
# ===============================
# MODEL PERFORMANCE
# ===============================
elif menu == "📊 Model Performance":

    st.title("📊 Model Performance")

    st.info("""
    Decision Tree dipilih sebagai model terbaik
    karena memiliki Accuracy tertinggi
    dibandingkan Logistic Regression + PCA dan KNN.
    """)

    col1,col2,col3 = st.columns(3)

    col1.metric("Decision Tree","74.35%")
    col2.metric("Logistic Regression","71.30%")
    col3.metric("KNN","70.73%")

    st.markdown("---")

    hasil = pd.DataFrame({
        "Model":[
            "Decision Tree",
            "Logistic Regression + PCA",
            "KNN"
        ],
        "Accuracy":[
            74.35,
            71.30,
            70.73
        ]
    })

    st.dataframe(hasil,use_container_width=True)

    st.bar_chart(
        hasil.set_index("Model")
    )

# ===============================
# ABOUT
# ===============================
elif menu == "👨‍💻 About":

    st.title("👨‍💻 About Project")

    st.markdown("""
## 🎓 Academic Success Prediction

Aplikasi ini dibuat sebagai **Project UAS Machine Learning**
menggunakan algoritma **Decision Tree** untuk memprediksi
status akademik mahasiswa berdasarkan dataset
**Predict Students Dropout and Academic Success**
dari **UCI Machine Learning Repository**.
""")

    st.markdown("---")

    # ===============================
    # DATA KELOMPOK
    # ===============================
    st.subheader("👥 Kelompok")

    data_kelompok = pd.DataFrame({
        "Nama": [
            "Muhammad Azka Al'asy'ari",
            "Muhammad Irvan Adriansyah",
            "Nasya Kiara Putri"
        ],
        "NIM": [
            "2410130010",
            "2410130001",
            "2410130013"
        ]
    })

    st.dataframe(
        data_kelompok,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    st.subheader("🛠 Teknologi yang Digunakan")

    st.markdown("""
- 🐍 Python
- 🎈 Streamlit
- 🤖 Scikit-Learn
- 📊 Pandas
- 🔢 NumPy
""")

    st.markdown("---")

    st.subheader("📈 Model Terbaik")

    st.success("""
**Decision Tree**

Accuracy : **74.35%**
""")

    st.success("Terima kasih telah menggunakan aplikasi Academic Success Prediction.")
