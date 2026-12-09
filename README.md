# 🌍 Earthquake Prediction Using Machine Learning

An academic Machine Learning project that explores earthquake magnitude prediction using historical seismic data and predictive modelling techniques.

The project combines data preprocessing, machine learning, deep learning experimentation, and web-based interfaces to demonstrate how historical earthquake records can be used to estimate earthquake magnitude.

## 📌 Project Overview

Earthquakes are natural phenomena that can cause significant damage to infrastructure and human life. Analysing historical seismic data can help researchers understand earthquake patterns and study relationships between seismic parameters.

This project aims to build a predictive system that estimates earthquake magnitude using historical earthquake records and selected seismic features.

**Note:** This is an educational prediction project, not a scientifically validated earthquake early-warning or earthquake forecasting system.

## ✨ Features

- **Historical Data Analysis:** Works with earthquake records containing geographical and seismic information.
- **Data Preprocessing:** Handles feature selection and preparation of earthquake data.
- **Machine Learning:** Explores predictive modelling for earthquake magnitude estimation.
- **Deep Learning:** Includes an LSTM model saved in Keras format.
- **Interactive Interface:** Includes Streamlit and Flask-based application components.
- **Magnitude Prediction:** Uses seismic parameters to estimate earthquake magnitude.
- **Data Visualisation:** Includes actual-versus-predicted magnitude visualisation.

## 🧠 Input Features

The prediction interface uses the following seismic parameters:

| Feature | Description |
|---|---|
| Latitude | Geographical latitude of the earthquake |
| Longitude | Geographical longitude of the earthquake |
| Depth | Depth of the earthquake in kilometres |
| Number of Stations | Number of seismic recording stations |

**Target Variable:** Earthquake Magnitude

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation |
| NumPy | Numerical computations |
| Scikit-learn | Machine learning |
| Pytorch TensorFlow / Keras | Deep learning and LSTM model |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| Streamlit | Interactive web interface |
| Flask | Backend API development |
| Joblib | Model serialisation |

## 📂 Project Structure

```text
Earthquake-Prediction-using-ML/
│
├── Earthquake_Data.csv
│
├── Model.ipynb
│
├── best_lstm_earthquake_model.keras
│
├── app.py
│
├── streamlit_app.py
│
├── index.html
│
└── requirements.txt
```

### File Description

| File | Description |
|---|---|
| `Earthquake_Data.csv` | Historical earthquake dataset |
| `Model.ipynb` | Jupyter Notebook for model development and experimentation |
| `best_lstm_earthquake_model.keras` | Saved LSTM model |
| `app.py` | Flask backend providing prediction and data endpoints |
| `streamlit_app.py` | Streamlit-based prediction interface |
| `index.html` | HTML frontend |
| `requirements.txt` | Python dependencies |

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Khulbe-Nitin/Earthquake-Prediction-using-ML.git
```

### 2. Navigate to the Project Directory

```bash
cd Earthquake-Prediction-using-ML
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

Additional application dependencies may be required:

```bash
pip install streamlit flask flask-cors
```

### 5. Explore the Model

Open the Jupyter Notebook:

```bash
jupyter notebook Model.ipynb
```

Run the notebook cells to explore the available model development and experimentation workflow.

## 📊 Prediction Workflow

The general prediction workflow is:

1. Load the historical earthquake dataset.
2. Inspect and preprocess the seismic records.
3. Select relevant input features.
4. Train and evaluate predictive models.
5. Save the trained model.
6. Provide seismic parameters through the application interface.
7. Generate an estimated earthquake magnitude.
8. Visualise prediction results.

## 🔮 Future Improvements

- Experiment with different machine learning algorithms.
- Improve model evaluation using appropriate regression metrics.
- Add more comprehensive data preprocessing and feature engineering.
- Integrate real-time earthquake datasets from reliable seismic data sources.
- Improve the user interface and application experience.
- Add interactive geographical visualisations.
- Compare traditional machine learning models with deep learning approaches.

## ⚠️ Limitations

- Predictions depend on the quality and availability of historical earthquake data.
- Model performance depends on the selected features and training methodology.
- Estimated earthquake magnitude should not be interpreted as a prediction of when or where an earthquake will occur.
- The project is intended for academic and educational experimentation.

## 👨‍💻 Author

**Nitin Khulbe** Btech CSE Guru Tegh Bahadur 4th Centenary Engineering College

GitHub: [@Khulbe-Nitin](https://github.com/Khulbe-Nitin)

## ⭐ Acknowledgements

This project was developed as part of an academic college project to explore Machine Learning, Deep Learning, seismic data analysis, and predictive modelling.

If you find this project interesting, consider giving the repository a ⭐ on GitHub!

---

*Built with Python, Machine Learning, and curiosity about seismic data.*
