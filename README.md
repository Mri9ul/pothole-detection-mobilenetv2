# 🛣️ Pothole Detection using MobileNetV2

This project uses **Deep Learning (Transfer Learning)** with MobileNetV2 to detect potholes in road images.

---

## ⚠️ Disclaimer

This project is for **educational purposes only** and should **NOT** be used for real-world road safety decisions without proper validation.

---

## 📌 Objective

The objective of this project is to:

* Build an image classification model to detect potholes
* Use transfer learning with MobileNetV2
* Improve model performance using image augmentation
* Deploy the model using a Streamlit web app

---

## 📊 Dataset

The dataset contains road images categorized into:

* **pothole** → images containing potholes
* **no_pothole** → images without potholes

---

## ⚙️ Project Workflow

1. Data collection
2. Image preprocessing
3. Data augmentation
4. Train-validation split
5. Transfer learning using MobileNetV2
6. Model training
7. Model evaluation
8. Model saving
9. Streamlit app development

---

## 🧠 Model Architecture

* Base Model: **MobileNetV2 (pretrained on ImageNet)**
* Custom Layers:

  * Global Average Pooling
  * Dense Layer (ReLU)
  * Output Layer (Sigmoid for binary classification)

---

* Model shows strong performance in detecting potholes from images

---

## 🖥️ Streamlit App

An interactive web app is built using Streamlit.

### Features:

* Upload road image
* Detect pothole presence
* Display prediction with confidence

---

## ▶️ Usage

1. Train the model using the notebook
2. Run the Streamlit app
3. Upload an image to detect potholes

---


