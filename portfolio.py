import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import webbrowser

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="Pavani Gowda | Data Analyst",
    layout="wide"
)

# ---------------- Clean Professional Theme ----------------
st.markdown("""
<style>
/* Main background */
.stApp {
    background: linear-gradient(120deg, #1f2937, #111827);
    color: blue;
    font-family: Arial, Helvetica, sans-serif;
}

/* Remove extra top spacing */
.block-container {
    padding-top: 1.2rem;
}

/* Card boxes */
.card {
    background-color: #2d3748;
    padding: 20px;
    border-radius: 10px;
    margin-bottom: 15px;
}

/* Headings */
h1, h2, h3 {
    color: #60a5fa;
}

/* Buttons */
.stButton>button, .stDownloadButton>button {
    background-color: #2563eb;
    color: green;
    border-radius: 6px;
    height: 38px;
    width: 100%;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)


# ---------------- Header ----------------
col1, col2, col3 = st.columns([4,2,2])

with col1:
    st.title("Pavani Gowda")
    st.write("Data Analyst Portfolio")

with col2:
    with open("Pavani_Gowda_Resume.pdf", "rb") as f:
        st.download_button("Download Resume", f)

with col3:
    if st.button("GitHub"):
        webbrowser.open_new_tab("https://github.com/Pavanigowda2005")


# ---------------- Layout (No Scroll) ----------------
left, right = st.columns([2,3])


# -------- LEFT COLUMN --------
with left:

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.header("About Me")
    st.write("""
    Aspiring Data Analyst with skills in Python, SQL, Excel, Power BI,
    Data Cleaning, and Visualization. Focused on solving real-world
    business problems using data.
    """)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.header("Skills")
    st.write("""
    Python  
    SQL  
    Excel  
    Power BI  
    Tableau  
    Statistics  
    Data Visualization
    """)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.header("Contact")
    st.write("Email: pavanipavani545@gmail.com")
    st.write("Phone: +91 9742202315")
    st.markdown('</div>', unsafe_allow_html=True)


# -------- RIGHT COLUMN --------
with right:

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.header("Projects")

    st.write("Heart Disease Prediction – Machine Learning classification model")
    st.write("Driver Drowsiness Detection – OpenCV real-time alert system")

    df = sns.load_dataset("iris")
    fig, ax = plt.subplots(figsize=(5,3))
    sns.scatterplot(data=df, x="sepal_length", y="sepal_width", hue="species", ax=ax)
    st.pyplot(fig)

    st.markdown('</div>', unsafe_allow_html=True)