import streamlit as st
import pickle

# Load the saved model
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

# Use a container to create a card-like border
with st.container(border=True):
    st.subheader("🌦️ Weather Classifier")
    
    # Input Form without pre-filled values
    temp = st.number_input("Temperature (°C)")
    humidity = st.number_input("Humidity (%)")
    
    # Predict Button
    if st.button("Predict Weather", type="primary"):
        prediction = model.predict([[temp, humidity]])
        
        # Display the result
        st.divider()
        st.caption("Prediction Result")
        st.subheader(f"{prediction[0]} 🌧️")
