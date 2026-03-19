# 🔥 Dynamic Pricing & Revenue Optimization Engine

## 📌 Overview

This project is a **Machine Learning-based Dynamic Pricing Engine** that predicts product demand and recommends the **optimal price to maximize profit** based on market conditions.

---

## 🚀 Features

* 📊 Predicts product demand using ML
* 💰 Calculates revenue and profit
* 🎯 Suggests optimal price for maximum profit
* 📉 Simulates multiple pricing scenarios
* 🇮🇳 Displays results in Indian Rupees (₹)
* 🌐 Interactive dashboard using Streamlit

---

## 🧠 How It Works

**Input → Model → Optimization → Output**

1. User provides:

   * Price
   * Competitor Price
   * Season (Peak/Normal)

2. ML Model:

   * Predicts demand

3. Engine:

   * Simulates multiple prices
   * Calculates profit

4. Output:

   * Best price recommendation
   * Revenue & profit insights

---

## 📂 Project Structure

dynamic_pricing_project/
│
├── data/              # Dataset (if used)
├── src/
│   ├── data_generation.py
│   ├── ml_model.py
│
├── venv/              # Virtual environment (ignore)
├── main.py            # Backend testing
├── app.py             # Streamlit web app
├── README.md

---

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/dynamic_pricing_project.git
cd dynamic_pricing_project
```

2. Create virtual environment:

```bash
python -m venv venv
```

3. Activate it:

```bash
venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

### Run backend:

```bash
python main.py
```

### Run web app:

```bash
streamlit run app.py
```

---

## 📊 Sample Output

* Predicted Demand: 125.94 units
* Revenue: ₹7,372.40
* Profit: ₹2,632.40
* Optimal Price: ₹90

---

## 💼 Real-World Use Cases

* E-commerce pricing optimization
* Retail demand forecasting
* Seasonal pricing strategies
* Competitor-based pricing decisions

---

## 🛠️ Tech Stack

* Python 🐍
* Pandas & NumPy
* Scikit-learn
* Streamlit

---

## 🎯 Future Improvements

* Real-time data integration
* Multi-product optimization
* Advanced ML models (XGBoost, Neural Networks)
* Deployment to cloud (AWS / Streamlit Cloud)

---

## 👨‍💻 Author

**Gowrishankar K**
B.Tech CSE (AI & DS)

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
