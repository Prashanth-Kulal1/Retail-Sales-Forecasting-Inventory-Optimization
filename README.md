# 🛒 Retail Sales Forecasting & Inventory Optimization System

## 📌 Project Overview

This project is an end-to-end **Retail Analytics System** that forecasts future sales and optimizes inventory decisions using data-driven techniques.

It simulates a real-world retail environment where businesses must predict demand and manage stock efficiently to avoid losses due to overstocking or stockouts.

---

## 🎯 Problem Statement

Retail businesses often struggle with:

* Uncertain customer demand
* Overstocking (increased holding cost)
* Stockouts (lost sales and poor customer experience)

This project solves these problems by:

* Forecasting future sales
* Calculating optimal inventory levels
* Generating reorder alerts

---

## 🏢 Industry Relevance

Used in:

* Supermarkets (D-Mart, Reliance Retail)
* E-commerce (Amazon, Flipkart)
* Retail chains (Walmart)

These systems help companies:

* Improve demand planning
* Reduce inventory cost
* Increase profitability

---

## 💡 Business Value

* 📈 Better demand prediction
* 📦 Optimized stock levels
* 🚨 Automated reorder alerts
* 💰 Reduced operational cost
* 😊 Improved customer satisfaction

---

## ⚙️ Tech Stack

* Python
* Pandas, NumPy
* Matplotlib
* Scikit-learn
* Streamlit (Dashboard)

---

## 🧠 Project Workflow

1. Data Generation (Synthetic Retail Dataset)
2. Data Cleaning & Preprocessing
3. Feature Engineering
4. Sales Forecasting Model
5. Inventory Optimization Logic
6. Visualization & Dashboard

---

## 🏗️ Project Architecture

```
Raw Data → Preprocessing → Feature Engineering → Forecast Model
        → Inventory Optimization → Dashboard → Business Insights
```

---

## 📁 Folder Structure

```
Retail-Sales-Forecasting-Inventory-Optimization/
│
├── app/
│   └── app.py                 # Streamlit Dashboard
│
├── data/
│   ├── raw/
│   │   └── sales.csv
│   └── processed/
│
├── outputs/
│   ├── forecast.csv
│   └── inventory_plan.csv
│
├── images/
│   ├── sales_trend.png
│   └── forecast.png
│
├── src/
│   ├── data_generator.py
│   ├── data_preprocessing.py
│   ├── feature_engineering.py
│   ├── forecasting.py
│   ├── inventory.py
│   └── visualization.py
│
├── main.py                   # Pipeline execution
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/Prashanth-Kulal1/Retail-Sales-Forecasting-Inventory-Optimization.git
cd Retail-Sales-Forecasting-Inventory-Optimization
```

### 2️⃣ Create Virtual Environment

#### Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

#### Mac/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run the Project

### Step 1: Run Pipeline

```bash
python main.py
```

This will:

* Generate dataset
* Train forecasting model
* Calculate inventory metrics
* Save outputs

---

### Step 2: Run Dashboard

```bash
streamlit run app/app.py
```

Open browser:

```
http://localhost:8501
```

---

## 📊 Dashboard Features

* 📈 Sales Trend Visualization
* 🔮 Demand Forecast (30 days)
* 📦 Inventory Optimization Metrics
* 🚨 Reorder Alert System
* 🎛️ Interactive Controls (Lead Time, Stock)

---

## 📊 Sample Output

### Inventory Metrics:

* Average Demand: ~49 units
* Safety Stock: ~30 units
* Reorder Point: ~279 units

---

## 📸 Screenshots

*Add screenshots here*

```
images/dashboard.png
images/forecast.png
images/inventory.png
```

---

## 🔮 Future Improvements

* Multi-product forecasting
* Store-wise analysis
* Real-time dashboard
* Price & promotion impact analysis
* ML models (XGBoost, Prophet)
* Deployment on cloud

---

## 📚 Learning Outcomes

* Time series forecasting
* Inventory optimization concepts
* End-to-end ML pipeline
* Dashboard development (Streamlit)
* Business problem solving

---

## 👨‍💻 Author

**Prashanth Kulal**

* GitHub: https://github.com/Prashanth-Kulal1
* LinkedIn: www.linkedin.com/in/prashanth-kulal-10266328b

---

## ⭐ If you like this project, give it a star!
