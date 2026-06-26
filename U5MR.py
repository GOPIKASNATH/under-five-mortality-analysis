import streamlit as st
import pickle
import pandas as pd


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Under Five Mortality Prediction",
    page_icon="👶",
    layout="wide"
)


# ---------------- STYLE ----------------

st.markdown(
"""
<style>

body {
    background-color:#f5f9ff;
}


h1 {
    color:#0B5394;
    text-align:center;
}


h2 {
    color:#134F5C;
}


.stButton button {

    width:100%;
    height:45px;
    border-radius:10px;
    background-color:#0B5394;
    color:white;
    font-size:18px;

}


div[data-testid="stMetric"] {

    background-color:#eaf4ff;
    padding:15px;
    border-radius:15px;

}


</style>

""",
unsafe_allow_html=True
)



# ---------------- LOAD MODEL ----------------

import os
import pickle

file_path = os.path.join(os.path.dirname(__file__), "competing_risk_rsf.pkl")

with open(file_path, "rb") as f:
    model = pickle.load(f)



# ---------------- HEADER ----------------


st.title("👶 Under Five Mortality Rate Prediction System")


st.markdown(
"""
### Machine Learning Based Mortality Risk Analysis

This application predicts under-five mortality risk using:

**Competing Risk Extra Survival Trees Model**

Factors considered:
- Child characteristics
- Maternal health factors
- Healthcare factors
- Household conditions

"""
)



# ---------------- SIDEBAR ----------------


st.sidebar.title("About Model")

st.sidebar.info(
"""
Model:
Extra Survival Trees
(Competing Risk)

Evaluation:
C-index = 0.773

Age classification:

0-12 months:
Infant death category

13-60 months:
Child death category

"""
)



# ---------------- INPUT SECTION ----------------


st.header("👩‍👦 Enter Child Information")


col1, col2 = st.columns(2)


with col1:


    child_id = st.text_input(
        "Child ID"
    )


    child_age = st.selectbox(
        "Child Age (months)",
        list(range(1,61))
    )


    sex = st.selectbox(
        "Sex of Child",
        [
        "0 - Female",
        "1 - Male"
        ]
    )


    birth_order = st.selectbox(
        "Birth Order",
        [
        "1 - One",
        "2 - Two",
        "3 - Three",
        "4 - Four or more"
        ]
    )


    birth_size = st.selectbox(
        "Child Size at Birth",
        [
        "1 - Small",
        "2 - Average",
        "3 - Large"
        ]
    )


    breastfeeding = st.selectbox(
        "Currently Breastfeeding",
        [
        "0 - No",
        "1 - Yes"
        ]
    )



with col2:


    region = st.selectbox(
        "Region",
        [
        "1 - Central",
        "2 - East",
        "3 - North",
        "4 - North East",
        "5 - South",
        "6 - West"
        ]
    )


    anc_visit = st.selectbox(
        "ANC Visit",
        [
        "0 - No ANC Visit",
        "1 - 1-3 ANC Visits",
        "2 - 4+ ANC Visits"
        ]
    )


    anemia = st.selectbox(
        "Anemia of Woman",
        [
        "1 - Severe",
        "2 - Moderate",
        "3 - Mild",
        "4 - Not Anemic"
        ]
    )


    household = st.selectbox(
        "Household Members",
        [
        "1 - 1-2 Members",
        "2 - 3-4 Members",
        "3 - 5+ Members"
        ]
    )


    mother_age = st.number_input(
        "Respondent Current Age",
        10,
        60
    )


    education = st.selectbox(
        "Women Education",
        [
        "0 - Illiterate",
        "1 - Literate"
        ]
    )



# ---------------- OTHER FACTORS ----------------


st.header("Additional Factors")


col3,col4,col5 = st.columns(3)


with col3:

    preceding = st.selectbox(
        "Preceding Birth Interval",
        [
        "1 - <24 months",
        "2 - 24-35 months",
        "3 - 36+ months"
        ]
    )


with col4:

    first_birth = st.selectbox(
        "Age at First Birth",
        [
        "1 - <=18 years",
        "2 - 19-30 years",
        "3 - >30 years"
        ]
    )


with col5:

    bmi = st.selectbox(
        "Body Mass Index",
        [
        "1 - Underweight",
        "2 - Normal",
        "3 - Overweight",
        "4 - Obese"
        ]
    )



# ---------------- PREDICTION ----------------


st.divider()


if st.button("🔍 Predict Mortality Risk"):



    if child_age <=12:

        category="Infant Death Category"

    else:

        category="Child Death Category"



    input_data = pd.DataFrame({


    "Sex_of_child":[int(sex[0])],

    "Birth_order":[int(birth_order[0])],

    "Child_size_at_birth":[int(birth_size[0])],

    "Preceding_birth_interval":[int(preceding[0])],

    "Respondent_current_age":[mother_age],

    "Women_education":[int(education[0])],

    "Age_at_first_birth":[int(first_birth[0])],

    "Body_mass_index":[int(bmi[0])],

    "Anemia_women":[int(anemia[0])],

    "Currently_breastfeeding":[int(breastfeeding[0])],

    "Region":[int(region[0])],

    "Anc_visit":[int(anc_visit[0])],

    "Household_members":[int(household[0])]


    })


    prediction=model.predict(
        input_data
    )


    st.subheader("Prediction Result")


    c1,c2 = st.columns(2)


    with c1:

        st.metric(
            "Age Category",
            category
        )


    with c2:

        st.metric(
            "Risk Value",
            prediction[0]
        )



    if prediction[0]==0:


        st.success(
        """
        ✅ Lower Mortality Risk

        The model predicts lower risk.
        """
        )


    else:


        st.error(
        """
        ⚠️ Higher Mortality Risk

        The model predicts higher risk.
        """
        )
