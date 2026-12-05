# 🎯 CareerIQ – Student Career Intelligence Platform

<p align="center">

  **An AI-Powered Platform for Student Career Prediction, Skill Gap Analysis and Personalized Learning Recommendations**

  ![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
  ![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)
  ![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit)
  ![Machine Learning](https://img.shields.io/badge/Machine%20Learning-XGBoost-orange)
  ![Database](https://img.shields.io/badge/Database-SQLite%20%7C%20PostgreSQL-blue)
  ![License](https://img.shields.io/badge/License-MIT-green)

</p>

---

## 📌 Project Overview

**CareerIQ** is an AI-powered Student Career Intelligence Platform designed to help students identify suitable career opportunities, evaluate their existing skills, discover skill gaps and follow personalized learning roadmaps.

The platform uses Machine Learning, Data Analytics and Web Development technologies to analyze student profiles and provide data-driven career recommendations.

It evaluates academic performance, technical skills, soft skills, projects, certifications and internship experience to predict suitable career categories using an XGBoost classification model.

CareerIQ also provides an integrated environment for career exploration, skill analysis and learning progress tracking.

## 🎯 Project Objectives

- Develop an intelligent student career prediction system.
- Analyze academic performance and technical skills.
- Identify student strengths and weaknesses.
- Recommend suitable career categories.
- Perform skill gap analysis.
- Generate personalized learning roadmaps.
- Track student learning progress.
- Provide an interactive and user-friendly dashboard.

---

## ✨ Key Features

### 1. 🔐 User Authentication
- Student registration and login.
- JWT-based authentication.
- Password hashing using Passlib.
- Protected API endpoints.
- Role-based authorization.

### 2. 👤 Student Profile Management
- Manage student information.
- Maintain academic records.
- Store projects, certifications and internship details.
- Maintain a centralized student profile.

### 3. 💻 Skills Management
- Manage technical skills.
- Track soft skills.
- Analyze individual skill levels.
- Maintain student skill records.

### 4. 🤖 AI-Based Career Prediction
- Predict suitable career categories.
- Uses a trained XGBoost classification model.
- Analyzes academic and skill-related information.
- Displays important prediction factors.
- Provides strengths and improvement suggestions.

### 5. 📊 Career Explorer
- Explore different career opportunities.
- Understand career-related skill requirements.
- Discover suitable professional paths.

### 6. 🎯 Skill Gap Analysis
- Compare existing student skills with career requirements.
- Identify missing or weaker skills.
- Highlight areas requiring improvement.
- Support better career preparation.

### 7. 📚 Personalized Learning Roadmap
- Generate structured learning steps.
- Recommend skill improvement activities.
- Track roadmap completion.
- Store student progress in the database.

### 8. 📈 Interactive Dashboard
- Student overview.
- Career prediction insights.
- Skill analysis.
- Learning progress.
- Interactive data visualizations.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.11 |
| Frontend | Streamlit |
| Backend | FastAPI |
| API Server | Uvicorn |
| Database | SQLite |
| Planned Production Database | Neon PostgreSQL |
| ORM | SQLAlchemy |
| Machine Learning | XGBoost, Scikit-learn |
| Data Processing | NumPy, Pandas |
| Model Storage | Joblib |
| Data Visualization | Matplotlib, Seaborn, Plotly |
| Authentication | JWT, Passlib |
| Validation | Pydantic |
| Development Environment | VS Code |
| Version Control | Git and GitHub |

---

## 🏗️ System Architecture

CareerIQ follows a layered architecture consisting of a frontend, backend, database and Machine Learning components.

```text
                 STUDENT / USER
                       |
                       v
              STREAMLIT FRONTEND
                       |
                       v
                FASTAPI BACKEND
                       |
          +------------+------------+
          |            |            |
          v            v            v
    Authentication  Business    Prediction
       Module        Logic        Service
          |            |            |
          +------------+------------+
                       |
                       v
                 SQLALCHEMY ORM
                       |
              +--------+--------+
              |                 |
              v                 v
          DATABASE         XGBOOST MODEL
              |                 |
              +--------+--------+
                       |
                       v
                PREDICTION RESULTS
                       |
                       v
               STREAMLIT DASHBOARD
```

### Architecture Components

**Frontend Layer:** Streamlit provides the interactive user interface.

**Backend Layer:** FastAPI manages API requests, authentication and business logic.

**Database Layer:** SQLAlchemy manages database operations and student information.

**Machine Learning Layer:** XGBoost generates career predictions and feature contributions.

---

## 🧠 Machine Learning Approach

CareerIQ uses the XGBoost classification algorithm to predict suitable career categories based on student attributes.

### Input Features

The model uses the following features:

- CGPA
- Python
- SQL
- Statistics
- Machine Learning
- Communication
- Aptitude
- Problem Solving
- Projects
- Certifications
- Internship

### Engineered Features

Additional features are calculated to represent student capabilities:

- Technical Skill Average
- Soft Skill Average
- Experience Score
- Overall Skill Score

### Machine Learning Workflow

```text
Student Dataset
      |
      v
Data Preprocessing
      |
      v
Feature Engineering
      |
      v
Training and Testing
      |
      v
XGBoost Model Training
      |
      v
Model Evaluation
      |
      v
Model Saving using Joblib
      |
      v
Career Prediction
      |
      v
Prediction Explanation
```

### Explainable AI

CareerIQ uses XGBoost prediction contributions through `pred_contribs=True` to identify important features influencing the prediction.

This helps students understand which attributes contribute to their predicted career category.

---

## 📂 Project Structure

```text
student-career-intelligence-platform/
│
├── backend/
│   ├── auth/
│   │   ├── dependencies.py
│   │   └── security.py
│   │
│   ├── database/
│   │   ├── database.py
│   │   ├── init_db.py
│   │   ├── seed_assessments.py
│   │   ├── seed_careers.py
│   │   └── seed_skills.py
│   │
│   ├── models/
│   ├── routes/
│   ├── schemas/
│   ├── services/
│   ├── utils/
│   │
│   └── main.py
│
├── frontend/
│   ├── assets/
│   ├── components/
│   ├── pages/
│   ├── services/
│   │   └── api.py
│   ├── utils/
│   │
│   └── app.py
│
├── ml/
│   ├── data/
│   │   ├── raw/
│   │   └── processed/
│   │
│   ├── evaluation/
│   ├── notebooks/
│   ├── prediction/
│   ├── preprocessing/
│   ├── saved_models/
│   └── training/
│
├── docs/
│
├── tests/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── student_career.db
```

---

## ⚙️ Installation and Setup

Follow these steps to run CareerIQ on your local machine.

### Prerequisites

Install the following:

- Python 3.11
- Visual Studio Code
- Git
- pip

### Step 1: Clone the Repository

```bash
git clone https://github.com/Mohnish4246/CareerIQ.git
```

### Step 2: Navigate to the Project Directory

```bash
cd CareerIQ
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

**Windows PowerShell:**

```powershell
venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
python -m pip install --upgrade pip
```

```bash
pip install -r requirements.txt
```

### Step 6: Configure Environment Variables

Create a `.env` file in the project root directory.

Use `.env.example` as a reference.

Example:

```env
APP_NAME=Student Career Intelligence Platform

DEBUG=True

DATABASE_URL=sqlite:///./student_career.db

JWT_SECRET_KEY=replace_with_a_secure_secret

JWT_ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=60

AI_API_KEY=
```

**Important:**
- Generate a secure JWT secret for your environment.
- Never upload your actual `.env` file to GitHub.
- Keep production secrets in your deployment platform's environment variables.

---

## 🗄️ Database Initialization

CareerIQ uses SQLite during local development.

Initialize the database by running:

```bash
python -m backend.database.init_db
```

Expected output:

```text
Database initialized successfully.
```

The initialization process creates database tables using SQLAlchemy models.

---

## 🚀 Running the Application

CareerIQ consists of two separate applications: FastAPI backend and Streamlit frontend.

Both must be running for the complete local application to work.

### 1. Start the FastAPI Backend

Open the first terminal and activate the virtual environment.

Run:

```bash
uvicorn backend.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

### 2. Access API Documentation

Open the following URL:

```text
http://127.0.0.1:8000/docs
```

FastAPI provides interactive Swagger documentation for testing API endpoints.

### 3. Start the Streamlit Frontend

Open a second terminal.

Activate the virtual environment and run:

```bash
streamlit run frontend/app.py
```

Frontend URL:

```text
http://localhost:8501
```

The CareerIQ application should now be accessible through your browser.

---

## 🔑 Environment Variables

| Variable | Description |
|---|---|
| APP_NAME | Application name |
| DEBUG | Development/debug mode |
| DATABASE_URL | Database connection string |
| JWT_SECRET_KEY | JWT signing secret |
| JWT_ALGORITHM | JWT algorithm |
| ACCESS_TOKEN_EXPIRE_MINUTES | Token expiration time |
| AI_API_KEY | Optional AI API key |

---

## 🧪 Testing

The project includes development and verification scripts for different components.

Important testing areas include:

- API startup testing.
- Authentication testing.
- JWT authorization testing.
- Database initialization testing.
- Machine Learning prediction testing.
- Feature engineering testing.
- Preprocessing pipeline testing.
- Frontend application testing.

Check installed dependencies:

```bash
pip check
```

Run available pytest tests from the project root:

```bash
pytest
```

---

## 🔒 Security Features

CareerIQ incorporates security mechanisms such as:

- JWT-based authentication.
- Password hashing.
- Protected API endpoints.
- Token validation.
- User authentication dependencies.
- Role-based authorization.
- Environment-based configuration.
- Production JWT secret validation.

Sensitive configuration values should be stored in environment variables and must not be committed to GitHub.

---

## 🌐 Deployment

CareerIQ is being prepared for separate frontend, backend and database deployment.

| Component | Planned Platform |
|---|---|
| Backend | Render |
| Frontend | Streamlit Community Cloud |
| Production Database | Neon PostgreSQL |
| Source Code | GitHub |

Production deployment and database migration should be completed and verified before considering the platform fully deployed.

---

## 🔮 Future Enhancements

Potential future improvements include:

- AI-based career counselling chatbot.
- Resume analysis and skill extraction.
- Job and internship recommendations.
- Personalized course recommendations.
- Advanced student performance analytics.
- Placement preparation assistance.
- Integration with external job platforms.
- Mobile application support.
- Advanced career prediction models.

---

## 🎓 Academic Project Information

**Project Name:** CareerIQ – Student Career Intelligence Platform

**Student Name:** Gurpreet Kaur

**Roll Number:** 2414505

**Degree:** B.Tech

**Branch:** Computer Science and Engineering

**Semester:** 7th Semester

**College:** Baba Banda Singh Bahadur Engineering College

**Location:** Fatehgarh Sahib, Punjab, India

---

## 📚 References

- Python: https://docs.python.org/3/
- FastAPI: https://fastapi.tiangolo.com/
- Streamlit: https://docs.streamlit.io/
- SQLAlchemy: https://docs.sqlalchemy.org/
- XGBoost: https://xgboost.readthedocs.io/
- Scikit-learn: https://scikit-learn.org/stable/
- NumPy: https://numpy.org/doc/
- Pandas: https://pandas.pydata.org/docs/

---

## 👩‍💻 Source Code

GitHub Repository:

**https://github.com/Mohnish4246/CareerIQ**

---

## ⭐ Project Highlights

CareerIQ combines Artificial Intelligence, Machine Learning, Web Development and Data Analytics to create an intelligent career guidance platform.

The primary goal is to help students understand their capabilities, identify career opportunities and develop the skills required for their professional growth.

<p align="center">

  **CAREERIQ – Empowering Students with Intelligent Career Insights.**

</p>