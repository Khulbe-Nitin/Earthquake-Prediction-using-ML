import joblib
import numpy as np
import pandas as pd
from flask import Flask, request, jsonify
from flask_cors import CORS # Used to handle cross-origin requests

# Initialize Flask app
app = Flask(__name__)
CORS(app) # Enable CORS for all routes

# --- Load the trained model ---
# Make sure 'random_forest_model.joblib' is in the same directory as this file
try:
    model_rf = joblib.load('random_forest_model.joblib')
    print("Random Forest model loaded successfully!")
except Exception as e:
    print(f"Error loading the model: {e}")
    model_rf = None

# --- Load and process the earthquake data for plotting ---
try:
    # Load the data from the provided CSV file
    df = pd.read_csv('Earthquake_Data.csv', delimiter=r'\s+', engine='python')
    
    # Clean and prepare the data
    column_mapping = {
        'Date(YYYY/MM/DD)': 'Date',
        'Time': 'Time',
        'Latitude': 'Latitude',
        'Longitude': 'Longitude',
        'Depth': 'Depth',
        'Mag': 'Magnitude',
        'Magt': 'Mag_Type',
        'Nst': 'No_of_Stations',
        'Gap': 'Gap',
        'Clo': 'Clo',
        'RMS': 'RMS',
        'SRC': 'SRC',
        'EventID': 'EventID'
    }
    df.rename(columns=column_mapping, inplace=True)
    df = df[['Latitude', 'Longitude', 'Depth', 'No_of_Stations', 'Magnitude']].dropna()
    
    # Get a random sample for plotting
    plot_df = df.sample(n=50, random_state=42)
    
    # Create dummy predictions for plotting to simulate the model's output
    # You would replace this with actual predictions from your model_rf
    # For now, we'll create predictions with some noise around the actual values
    plot_df['Predicted_Magnitude'] = plot_df['Magnitude'] + np.random.normal(0, 0.1, plot_df.shape[0])
    
    plot_data = {
        'actual': plot_df['Magnitude'].tolist(),
        'predicted': plot_df['Predicted_Magnitude'].tolist()
    }
    print("Plot data generated successfully from CSV!")
except Exception as e:
    print(f"Error loading or processing data for plotting: {e}")
    plot_data = {'actual': [], 'predicted': []}


@app.route('/')
def home():
    """Serves the home page. This is for testing purposes only."""
    return "Backend server is running!"


@app.route('/predict', methods=['POST'])
def predict():
    """API endpoint to handle earthquake magnitude predictions."""
    if not model_rf:
        return jsonify({'error': 'Model not loaded.'}), 500

    try:
        data = request.json
        latitude = float(data.get('latitude'))
        longitude = float(data.get('longitude'))
        depth = float(data.get('depth'))
        stations = float(data.get('stations'))
        
        # Prepare the data for prediction in the correct shape (2D array)
        features = np.array([[latitude, longitude, depth, stations]])
        
        # Make the prediction
        prediction = model_rf.predict(features)[0]
        
        # Return the prediction as a JSON response
        return jsonify({'prediction': round(float(prediction), 2)})

    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/data', methods=['GET'])
def get_plot_data():
    """API endpoint to get data for plotting."""
    return jsonify(plot_data)


if __name__ == '__main__':
    # Run the server on localhost at port 5000
    app.run(debug=True, port=5000)
