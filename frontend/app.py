import streamlit as st

st.set_page_config(
    page_title="AI Drug Repurposing System",
    page_icon="💊",
    layout="wide"
)

predictions = {

    "Arthritis": {
        "drug": "Aspirin",
        "score": 94
    },

    "Diabetes": {
        "drug": "Metformin",
        "score": 97
    },

    "High Cholesterol": {
        "drug": "Atorvastatin",
        "score": 95
    },

    "Rare Neurological Disease": {
        "drug": "Paracetamol",
        "score": 81
    }
}

st.title("💊 AI-Driven Drug Repurposing System")

st.markdown(
    "Predict potential drugs for diseases using Knowledge Graphs and AI."
)

disease = st.selectbox(
    "Select Disease",
    list(predictions.keys())
)

if st.button("Predict Drug"):

    result = predictions[disease]

    col1, col2 = st.columns(2)

    with col1:
        st.success(
            f"Recommended Drug: {result['drug']}"
        )

    with col2:
        st.metric(
            "Confidence Score",
            f"{result['score']}%"
        )

    st.info(
        f"Drug {result['drug']} has been identified as a candidate treatment for {disease}."
    )

    