import os
import numpy as np
import pandas as pd
import joblib
import streamlit as st

st.set_page_config(page_title="Car Price Predictor", page_icon="🚗", layout="wide")

st.title("🚗 Car Price Predictor")
st.caption("Uses your saved XGBoost model + ColumnTransformer from Preprocessing_Revised.ipynb")

# ----------------------------------------------------------------------------
# Load saved artifacts from disk (same folder as this script, by default)
# ----------------------------------------------------------------------------

ARTIFACT_DIR = os.path.dirname(os.path.abspath(__file__))

CT_PATH = os.path.join(ARTIFACT_DIR, "preprocessing_pipeline.pkl")
MODEL_PATH = os.path.join(ARTIFACT_DIR, "car_price_prediction_xgb_model.pkl")
COLS_PATH = os.path.join(ARTIFACT_DIR, "feature_columns.pkl")
CATS_PATH = os.path.join(ARTIFACT_DIR, "categories.pkl")


@st.cache_resource(show_spinner=False)
def load_artifacts():
    missing = [p for p in (CT_PATH, MODEL_PATH, COLS_PATH) if not os.path.exists(p)]
    if missing:
        return None, None, None, None, missing

    ct = joblib.load(CT_PATH)
    model = joblib.load(MODEL_PATH)
    feature_columns = joblib.load(COLS_PATH)
    categories = joblib.load(CATS_PATH) if os.path.exists(CATS_PATH) else {}
    return ct, model, feature_columns, categories, []


ct, model, feature_columns, categories, missing = load_artifacts()

if missing:
    st.error(
        "Missing required file(s) in `{}`:\n\n{}\n\n"
        "Place `preprocessing_pipeline.pkl`, `car_price_prediction_xgb_model.pkl`, "
        "and `feature_columns.pkl` (all produced by your notebook's `joblib.dump` calls) "
        "in the same folder as this script — `categories.pkl` is optional.".format(
            ARTIFACT_DIR, "\n".join(f"- {os.path.basename(p)}" for p in missing)
        )
    )
    st.stop()

st.success("Model and pipeline loaded.")

# ----------------------------------------------------------------------------
# Manual feature engineering NOT captured in the saved ColumnTransformer
# (this logic is deterministic string/number parsing from the notebook's
# "Load & Basic Cleaning" and "Engine Volume -> Engine Size + Turbo" cells,
# applied before the ColumnTransformer, so it isn't part of the pickled ct)
# ----------------------------------------------------------------------------

def cat_input(label, key):
    opts = categories.get(key)
    if opts:
        return st.selectbox(label, opts)
    return st.text_input(label)


st.header("Enter car details")

col1, col2, col3 = st.columns(3)

with col1:
    manufacturer = cat_input("Manufacturer", "Manufacturer")
    model_name = cat_input("Model", "Model")
    category = cat_input("Category", "Category")
    fuel_type = cat_input("Fuel type", "Fuel type")
    gear_box_type = cat_input("Gear box type", "Gear box type")
    drive_wheels = cat_input("Drive wheels", "Drive wheels")

with col2:
    color = cat_input("Color", "Color")
    wheel = cat_input("Wheel", "Wheel")
    doors = st.selectbox("Doors", ["2-3", "4-5", ">5"])
    leather_interior = st.selectbox("Leather interior", ["No", "Yes"])
    prod_year = st.number_input("Production year", min_value=1950, max_value=2026, value=2015, step=1)
    turbo = st.selectbox("Turbo", ["No", "Yes"])

with col3:
    levy_known = st.checkbox("Levy known?", value=False)
    levy = st.number_input("Levy", min_value=0.0, value=0.0, step=1.0, disabled=not levy_known)
    mileage = st.number_input("Mileage (km)", min_value=0, value=100000, step=1000)
    cylinders = st.number_input("Cylinders", min_value=1.0, max_value=16.0, value=4.0, step=1.0)
    airbags = st.number_input("Airbags", min_value=0, max_value=16, value=4, step=1)
    engine_size = st.number_input("Engine size (L)", min_value=0.1, max_value=10.0, value=2.0, step=0.1)

if st.button("Predict price", type="primary"):
    raw_input = {
        "Manufacturer": manufacturer,
        "Model": model_name,
        "Prod. year": int(prod_year),
        "Category": category,
        "Leather interior": leather_interior,
        "Fuel type": fuel_type,
        "Mileage": int(mileage),
        "Levy": levy if levy_known else np.nan,
        "Cylinders": float(cylinders),
        "Gear box type": gear_box_type,
        "Drive wheels": drive_wheels,
        "Doors": doors,
        "Wheel": wheel,
        "Color": color,
        "Airbags": int(airbags),
        "Turbo": 1 if turbo == "Yes" else 0,
        "Engine_Size": float(engine_size),
    }

    row = pd.DataFrame([raw_input])
    try:
        encoded = ct.transform(row)
    except Exception as e:
        st.error(f"The ColumnTransformer couldn't transform this input: {e}")
        st.stop()

    encoded = encoded.reindex(columns=feature_columns, fill_value=0)
    price = model.predict(encoded)[0]
    st.metric("Predicted price", f"${price:,.0f}")