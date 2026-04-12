import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Load the trained model and the data
@st.cache_resource
def load_resources():
    try:
        model = joblib.load('random_forest_model.joblib')
        df = pd.read_csv('Earthquake_Data.csv', delimiter=r'\s+', engine='python')
        df.rename(columns={
            'Date(YYYY/MM/DD)': 'Date',
            'Time': 'Time',
            'Mag': 'Magnitude',
            'Magt': 'Mag_Type',
            'Nst': 'No_of_Stations',
        }, inplace=True)
        return model, df
    except FileNotFoundError:
        st.error("Model or data file not found. Please ensure 'random_forest_model.joblib' and 'Earthquake_Data.csv' are in the same directory.")
        return None, None

model, df = load_resources()

if model is None or df is None:
    st.stop()

# Get data ranges for input fields
min_lat, max_lat = df['Latitude'].min(), df['Latitude'].max()
min_lon, max_lon = df['Longitude'].min(), df['Longitude'].max()
min_depth, max_depth = df['Depth'].min(), df['Depth'].max()
min_stations, max_stations = df['No_of_Stations'].min(), df['No_of_Stations'].max()

# --- App Title and Description ---
st.title("Earthquake Magnitude Predictor")
st.markdown("Use this app to predict the magnitude of an earthquake based on its seismic properties.")
st.markdown("---")

# --- Input Fields ---
st.header("Input Features")
col1, col2 = st.columns(2)
with col1:
    latitude = st.number_input(f"Latitude (deg)", min_value=min_lat, max_value=max_lat, value=float(df['Latitude'].mean()), step=0.1)
    depth = st.number_input(f"Depth (km)", min_value=min_depth, max_value=max_depth, value=float(df['Depth'].mean()), step=0.1)
with col2:
    longitude = st.number_input(f"Longitude (deg)", min_value=min_lon, max_value=max_lon, value=float(df['Longitude'].mean()), step=0.1)
    stations = st.number_input(f"Number of Stations", min_value=min_stations, max_value=max_stations, value=float(df['No_of_Stations'].mean()), step=1.0)

# --- Prediction ---
if st.button("Predict Magnitude"):
    input_data = np.array([[latitude, longitude, depth, stations]])
    prediction = model.predict(input_data)[0]
    st.success(f"**Predicted Magnitude:** {prediction:.2f}")

st.markdown("---")

# --- Performance Plot ---
st.header("Model Performance Plot")

# Generate some sample data for plotting (you would use your test set here)
# For this example, we'll use a random sample from the original data
plot_df = df.sample(n=50, random_state=42)
plot_df['Predicted_Magnitude'] = model.predict(plot_df[['Latitude', 'Longitude', 'Depth', 'No_of_Stations']])

fig, ax = st.pyplot()
ax.scatter(plot_df['Magnitude'], plot_df['Predicted_Magnitude'], color='blue', alpha=0.6)
ax.plot(ax.get_xlim(), ax.get_xlim(), '--', color='red', label='Ideal Prediction')
ax.set_xlabel("Actual Magnitude")
ax.set_ylabel("Predicted Magnitude")
ax.set_title("Actual vs. Predicted Magnitude (Sample)")
ax.legend()
st.pyplot(fig)
