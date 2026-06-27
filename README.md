# 🛍️ ShopSight AI

An intelligent product monitoring and market analytics platform that collects product data from e-commerce websites, tracks price changes, analyzes discounts and ratings, and generates business insights through an interactive dashboard.

---

## 🚀 Features

* Multi-source product scraping
* Product price tracking
* Discount analysis
* Rating analysis
* Market insights generation
* CSV, Excel, and PDF report exports
* FastAPI backend
* Interactive Streamlit dashboard
* Automated scraping scheduler

---

## 🏗️ Project Structure

```text
ShopSight-AI/
│
├── app/
│   ├── api/
│   ├── scraper/
│   ├── database/
│   ├── analytics/
│   ├── exports/
│   └── utils/
│
├── dashboard/
├── data/
├── tests/
│
├── requirements.txt
├── .env
├── README.md
└── run.py
```

---

## 🛠️ Technologies Used

* Python
* FastAPI
* SQLAlchemy
* SQLite
* BeautifulSoup4
* Pandas
* Plotly
* Streamlit
* OpenPyXL
* ReportLab
* APScheduler

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone <repository-url>
cd ShopSight-AI
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

### Step 1: Start Backend Server

```bash
python run.py
```

Backend will run at:

```text
http://localhost:8000
```

API Documentation:

```text
http://localhost:8000/docs
```

---

### Step 2: Launch Dashboard

Open a new terminal and run:

```bash
streamlit run dashboard/Home.py
```

Dashboard will be available at:

```text
http://localhost:8501
```

---

## 🧪 Running Tests

Run all tests:

```bash
pytest
```

Run individual test files:

```bash
pytest tests/test_scraper.py
pytest tests/test_database.py
pytest tests/test_analytics.py
```

---

## 📊 Dashboard Modules

* Home Dashboard
* Product Intelligence
* Analytics Dashboard
* Price Trends Dashboard
* Reports Dashboard

---

## 📄 Export Formats

* CSV Reports
* Excel Reports
* PDF Reports

---

## 👨‍💻 Developed For

**SkillCraft Technology Internship**

Project: **ShopSight AI – Intelligent Product Monitoring & Market Analytics Platform**
