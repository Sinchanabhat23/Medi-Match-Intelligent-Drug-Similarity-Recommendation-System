
import streamlit as st
import pickle
import pandas as pd

# Load data
med_dict = pickle.load(open('medicine_dict.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

medicines = pd.DataFrame(med_dict)
medicine_list = medicines['Drug_Name'].values

st.set_page_config(page_title="Medicine Recommendation & Comparison System", layout="centered")

st.title("💊 Medi-Match — Intelligent Drug Similarity & Recommendation System")

# ---------------- ORIGINAL FEATURE ----------------
st.subheader("🔹 Recommend Similar Medicines")

selected_medicine = st.selectbox(
    "Type or select a medicine",
    medicine_list
)

def recommend(medicine):
    index = medicines[medicines['Drug_Name'] == medicine].index[0]
    distances = similarity[index]
    med_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommendations = []
    for i in med_list:
        recommendations.append(medicines.iloc[i[0]].Drug_Name)
    return recommendations

if st.button("Recommend"):
    recommendations = recommend(selected_medicine)
    for med in recommendations:
        st.write(med)

# ---------------- NEW FEATURE ADDED ----------------
st.divider()
st.subheader("🔍 Compare Two Medicines")

med1 = st.selectbox("Select first medicine", medicine_list, key="med1")
med2 = st.selectbox("Select second medicine", medicine_list, key="med2")

if st.button("Compare Medicines"):
    if med1 != med2:
        idx1 = medicines[medicines['Drug_Name'] == med1].index[0]
        idx2 = medicines[medicines['Drug_Name'] == med2].index[0]

        score1 = sum(similarity[idx1])
        score2 = sum(similarity[idx2])

        if score1 > score2:
            st.success(f"{med1} is generally more preferred based on similarity analysis.")
        elif score2 > score1:
            st.success(f"{med2} is generally more preferred based on similarity analysis.")
        else:
            st.info("Both medicines are equally suitable.")
    else:
        st.warning("Please select two different medicines.")

st.caption("⚠️ This system is for informational purposes only.")
