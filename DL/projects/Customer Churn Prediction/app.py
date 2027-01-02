import streamlit as st
import pandas as pd
import numpy as np
import joblib
from tensorflow import keras

# -------------------------------
# Page Configuration
# -------------------------------

st.set_page_config(
    page_title="Customer Churn Predictor",
    layout="wide"
)

THRESHOLD = 0.4


# -------------------------------
# Load Saved Models
# -------------------------------

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

@st.cache_resource
def load_artifacts():
    model = keras.models.load_model(BASE_DIR / "churn_model.keras")
    preprocessor = joblib.load(BASE_DIR / "preprocessor.pkl")

    return model, preprocessor


model, preprocessor = load_artifacts()


# -------------------------------
# Custom CSS
# -------------------------------

st.markdown("""
<style>
    .main {
        background-color: #0e1117;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #f1f5f9;
    }

    .subtitle {
        color: #94a3b8;
        font-size: 1rem;
    }

    div[data-testid="stMetric"] {
        background-color: #1e293b;
        padding: 18px;
        border-radius: 12px;
    }

    div.stButton > button {
        width: 100%;
        border-radius: 8px;
        height: 3rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)


# -------------------------------
# Header
# -------------------------------

st.markdown(
    '<div class="main-title">Customer Churn Predictor</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-powered customer retention analysis</div>',
    unsafe_allow_html=True
)

st.divider()

st.info("Classification threshold: 0.40")


# -------------------------------
# Customer Input Form
# -------------------------------

st.subheader("Customer Information")

with st.form("customer_form"):

    # Demographics
    st.markdown("### Customer Demographics")

    col1, col2, col3 = st.columns(3)

    with col1:
        gender = st.selectbox(
            "Gender",
            ["Female", "Male"]
        )

    with col2:
        senior_citizen = st.selectbox(
            "Senior Citizen",
            [0, 1],
            format_func=lambda x: "Yes" if x == 1 else "No"
        )

    with col3:
        partner = st.selectbox(
            "Has Partner?",
            ["Yes", "No"]
        )

    col1, col2 = st.columns(2)

    with col1:
        dependents = st.selectbox(
            "Has Dependents?",
            ["Yes", "No"]
        )

    with col2:
        tenure = st.number_input(
            "Tenure (Months)",
            min_value=0,
            max_value=72,
            value=12
        )

    st.divider()

    # Services
    st.markdown("### Services")

    col1, col2 = st.columns(2)

    with col1:
        phone_service = st.selectbox(
            "Phone Service",
            ["Yes", "No"]
        )

        multiple_lines = st.selectbox(
            "Multiple Lines",
            ["No", "Yes", "No phone service"]
        )

        internet_service = st.selectbox(
            "Internet Service",
            ["DSL", "Fiber optic", "No"]
        )

        online_security = st.selectbox(
            "Online Security",
            ["Yes", "No"]
        )

        online_backup = st.selectbox(
            "Online Backup",
            ["Yes", "No"]
        )

        device_protection = st.selectbox(
            "Device Protection",
            ["Yes", "No"]
        )

    with col2:
        tech_support = st.selectbox(
            "Tech Support",
            ["Yes", "No"]
        )

        streaming_tv = st.selectbox(
            "Streaming TV",
            ["Yes", "No"]
        )

        streaming_movies = st.selectbox(
            "Streaming Movies",
            ["Yes", "No"]
        )

    st.divider()

    # Account Information
    st.markdown("### Account Information")

    col1, col2 = st.columns(2)

    with col1:
        contract = st.selectbox(
            "Contract",
            ["Month-to-month", "One year", "Two year"]
        )

        paperless_billing = st.selectbox(
            "Paperless Billing",
            ["Yes", "No"]
        )

        payment_method = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )

    with col2:
        monthly_charges = st.number_input(
            "Monthly Charges ($)",
            min_value=0.0,
            max_value=200.0,
            value=70.0,
            step=1.0
        )

        total_charges = st.number_input(
            "Total Charges ($)",
            min_value=0.0,
            value=840.0,
            step=10.0
        )

    st.divider()

    submitted = st.form_submit_button(
        "Predict Customer Churn",
        type="primary"
    )



# -------------------------------
# Prediction
# -------------------------------

if submitted:

    input_data = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone_service,
        "MultipleLines": multiple_lines,
        "InternetService": internet_service,
        "OnlineSecurity": online_security,
        "OnlineBackup": online_backup,
        "DeviceProtection": device_protection,
        "TechSupport": tech_support,
        "StreamingTV": streaming_tv,
        "StreamingMovies": streaming_movies,
        "Contract": contract,
        "PaperlessBilling": paperless_billing,
        "PaymentMethod": payment_method,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges
    }])

    try:
        # Apply the fitted preprocessing pipeline
        transformed_data = preprocessor.transform(input_data)

        
        st.write("Preprocessor features:",
         len(preprocessor.get_feature_names_out()))

        # Convert DataFrame to NumPy if necessary
        transformed_data = np.asarray(
            transformed_data,
            dtype=np.float32
        )

        # Predict churn probability
        probability = float(
            model.predict(transformed_data, verbose=0).ravel()[0]
        )

        prediction = int(probability >= THRESHOLD)

        st.divider()
        st.subheader("Prediction Results")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Churn Probability",
                f"{probability:.2%}"
            )

        with col2:
            st.metric(
                "Classification Threshold",
                f"{THRESHOLD:.0%}"
            )

        st.progress(float(np.clip(probability, 0, 1)))

        if prediction == 1:
            st.error(
                "⚠️ Customer is predicted to churn."
            )

            st.markdown(
                "Consider reviewing this customer's account "
                "and exploring appropriate retention measures."
            )

        else:
            st.success(
                "Customer is predicted to stay."
            )

            st.markdown(
                "The model currently predicts a lower likelihood "
                "of customer churn."
            )

        st.caption(
            "Predictions are model estimates, not guarantees "
            "of future customer behaviour."
        )

    except Exception as e:
        st.error(f"Prediction failed: {e}")