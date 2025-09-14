# 🖼️ Handwritten Digit Recognition Web App

This is a simple **Streamlit web application** that predicts handwritten digits (0–9) from uploaded images using a trained ML model (e.g., SVM, Logistic Regression, etc.).  
The app preprocesses the input image into **28×28 grayscale pixels** and feeds it into the model for prediction.

---

## 🚀 Features
- Upload an image (`.jpg`, `.jpeg`, `.png`).
- Automatic preprocessing:
  - Convert to grayscale.
  - Resize to `28×28`.
  - Flatten into `784` features (like MNIST dataset).
- Predict digit using the trained ML pipeline (`prediction_pipeline.py`).
- Display result interactively.