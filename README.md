# 🚗 Used Car Price Predictor

A machine learning web app that predicts the price of a used car based on its specifications, built with **Linear Regression** and deployed using **Streamlit**.

## 🔗 Live Demo
[https://used-car-price-predictorr.streamlit.app/]

## 📌 Overview
This project uses a Linear Regression model trained on used car listing data to estimate a car's resale price based on features like manufacturing year, kilometers driven, fuel type, body type, transmission, and brand.

## 🧠 Model
- **Algorithm:** Linear Regression
- **Library:** scikit-learn
- **Input features:**
  - `yr_mfr` — Year of manufacture
  - `kms_run` — Kilometers driven
  - `total_owners` — Number of previous owners
  - `broker_quote` — Broker's quoted price
  - `fuel_type` — Diesel, Petrol, Electric, Petrol & CNG, Petrol & LPG
  - `body_type` — Hatchback, Sedan, SUV, Luxury Sedan, Luxury SUV
  - `transmission` — Manual or Automatic
  - `make` — Car brand (BMW, Toyota, Hyundai, etc.)
- **Output:** Predicted car price (₹)

## 🛠️ Tech Stack
- Python
- pandas, NumPy
- scikit-learn
- Streamlit

## 📁 Project Structure
```
LINEAR_REGRESSION/
├── app.py                  # Streamlit app
├── linear_reg_model.pkl    # Trained model
├── feature.pkl             # List of feature columns used by the model
└── requirements.txt        # Python dependencies
```

## 🚀 Running Locally

1. Clone this repository
   ```bash
   git clone https://github.com/gayatrijg05-JG/BREAST_CANCER-PRDICTOR.git
   cd BREAST_CANCER-PREDICTOR
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app
   ```bash
   streamlit run app.py
   ```

4. Open `http://localhost:8501` in your browser

## ☁️ Deployment
This app is deployed on **Streamlit Community Cloud**. Any push to the `main` branch automatically redeploys the live app.

## ⚠️ Note
Predictions are estimates based on historical listing data and should be used as a reference only, not a guaranteed valuation.

## 👤 Author
[GAYATRI]
