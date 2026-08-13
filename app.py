import streamlit as st
import pandas as pd
import joblib

# Load the trained Decision Tree model and training feature columns
model = joblib.load("decision_tree_model.pkl")
model_columns = joblib.load("model_columns.pkl")

# App title and description
st.title("Predictive Maintenance App")
st.write("Enter the machine operating conditions below to predict whether a machine failure will occur.")

# Input fields for the user
machine_type = st.selectbox("Machine Type", ["L", "M", "H"])
air_temp = st.number_input("Air temperature [K]", value=298.1, format="%.1f")
process_temp = st.number_input("Process temperature [K]", value=308.6, format="%.1f")
rotational_speed = st.number_input("Rotational speed [rpm]", value=1551, step=1)
torque = st.number_input("Torque [Nm]", value=42.8, format="%.1f")
tool_wear = st.number_input("Tool wear [min]", value=0, step=1)

# Button to trigger prediction
if st.button("Predict Machine Failure"):
    # 1. Create a DataFrame from user inputs
    input_data = pd.DataFrame({
        "Air temperature [K]": [air_temp],
        "Process temperature [K]": [process_temp],
        "Rotational speed [rpm]": [rotational_speed],
        "Torque [Nm]": [torque],
        "Tool wear [min]": [tool_wear],
        "Type": [machine_type]
    })
    
    # 2. One-hot encode the Machine Type
    input_encoded = pd.get_dummies(input_data, columns=["Type"], dtype=int)
    
    # 3. Ensure input DataFrame matches exact training columns and order
    for col in model_columns:
        if col not in input_encoded.columns:
            input_encoded[col] = 0
    input_encoded = input_encoded[model_columns]
    
    # 4. Make prediction using the loaded model
    prediction = model.predict(input_encoded)[0]
    
    # 5. Display the result
    if prediction == 0:
        st.success("No Failure Predicted")
    else:
        st.error("Machine Failure Predicted")
