# 🛡️ Campus CyberGuard – AI-Powered Campus Notice Analysis

**An AI-powered application for analysing campus notices, identifying potentially suspicious communications, and generating intelligent explanations to support cybersecurity awareness.**

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange)
![NLP](https://img.shields.io/badge/NLP-TF--IDF-green)
![Backend](https://img.shields.io/badge/Backend-FastAPI-009688?logo=fastapi)
![Database](https://img.shields.io/badge/Database-SQL%20Server-red?logo=microsoftsqlserver)
![Generative AI](https://img.shields.io/badge/GenAI-Ollama-black)
![Status](https://img.shields.io/badge/Status-In%20Progress-yellow)

## 📌 Project Overview

Campus CyberGuard is an AI-powered campus notice analysis system designed to analyse institutional communications and identify notices that may require additional verification.

The application combines Natural Language Processing (NLP), Machine Learning, Generative AI, and database technologies to provide an intelligent notice analysis workflow.

It uses a Logistic Regression classification model to classify notices into two categories:

- **Routine:** Notices that can be treated as routine based on the trained model.
- **Review Required:** Notices that may contain suspicious patterns and require human verification.

A locally running Large Language Model (LLM) generates human-readable explanations to help users understand the model's predictions.

**Important:** Campus CyberGuard supports human review and cybersecurity awareness. It does not automatically certify notices as genuine or fraudulent.

## 🎯 Project Objectives

- Analyse campus notices using AI and NLP techniques.
- Identify potentially suspicious or unusual communications.
- Classify notices into Routine and Review Required categories.
- Generate understandable explanations for ML predictions.
- Maintain prediction history using SQL Server.
- Provide an integrated web interface for notice analysis.
- Encourage informed decision-making and campus cybersecurity awareness.

## ✨ Key Features

- **Notice Classification:** ML-based classification using Logistic Regression.
- **Text Processing:** Text normalization, tokenization, TF-IDF and N-gram analysis.
- **Prediction Confidence:** Displays classification probabilities.
- **AI-Powered Explanations:** Uses Ollama and Qwen3 1.7B to explain predictions.
- **REST API:** Backend services developed using FastAPI.
- **Database Integration:** Stores prediction history in SQL Server.
- **Interactive Dashboard:** HTML, CSS and JavaScript-based interface.
- **API Documentation:** Interactive API testing through Swagger UI.

## 🏗️ System Architecture

The application follows an integrated AI application architecture.

```text
             Campus Notice Input
                      |
                      v
             Frontend Interface
             HTML / CSS / JS
                      |
                      v
                FastAPI Backend
                      |
              +-------+-------+
              |               |
              v               v
        NLP Processing    SQL Server
              |           Database
              v
        TF-IDF Vectorizer
              |
              v
       Logistic Regression
              |
              v
       Classification Result
              |
         +----+----+
         |         |
         v         v
      Routine   Review Required
         |         |
         +----+----+
              |
              v
        Ollama + Qwen3
        AI Explanation
              |
              v
       Result Visualization
              |
              v
        Prediction History
```

## 🔄 Technical Workflow

### 1. Data Engineering
- Extracted and explored approximately 12,000 campus notices.
- Cleaned and preprocessed textual data.
- Prepared data for machine learning.

### 2. Natural Language Processing
- Text normalization.
- Tokenization.
- TF-IDF vectorization.
- N-gram feature extraction and analysis.

### 3. Machine Learning
- Developed a Logistic Regression classification model.
- Trained the model to classify notices into Routine and Review Required categories.
- Generated classification probabilities.

### 4. Model Evaluation
Evaluated the model using:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix
- Classification probabilities

### 5. Generative AI Integration
- Integrated Ollama for local LLM execution.
- Used Qwen3 1.7B for generating human-readable explanations.
- Connected AI-generated explanations with ML prediction results.

### 6. Database Development
- Designed relational tables using SQL Server.
- Integrated Python with SQL Server using PyODBC.
- Implemented prediction history management.

### 7. Backend Development
- Developed REST APIs using FastAPI.
- Implemented request and response validation using Pydantic.
- Used JSON for data exchange.
- Integrated Swagger UI for API documentation and testing.

### 8. Frontend Development
- Developed the interface using HTML, CSS and JavaScript.
- Integrated frontend components with backend APIs.
- Implemented prediction visualization and database history retrieval.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| NLP | TF-IDF, N-grams, Tokenization |
| ML Algorithm | Logistic Regression |
| Model Persistence | Joblib |
| Database | Microsoft SQL Server |
| Database Connectivity | PyODBC |
| Generative AI | Ollama, Qwen3 1.7B |
| API Communication | Requests, JSON |
| Backend | FastAPI, Pydantic |
| Server | Uvicorn |
| API Documentation | Swagger UI |
| Frontend | HTML, CSS, JavaScript |
| Development Environment | VS Code |
| Version Control | Git, GitHub |

## 📊 Dataset

The project uses approximately **12,000 campus notices** for data exploration, preprocessing and machine learning development.

The dataset is processed to prepare textual features for classification.

No real banking or financial data is involved in this project.

## 🚀 Getting Started

### Prerequisites

Make sure the following tools are installed:

- Python
- Microsoft SQL Server
- SQL Server Management Studio (SSMS)
- Ollama
- Git
- Visual Studio Code

### Installation

**1. Clone the repository**

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Campus-CyberGuard
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the environment**

Windows:

```bash
venv\Scripts\activate
```

**4. Install dependencies**

If a `requirements.txt` file is available:

```bash
pip install -r requirements.txt
```

**5. Configure SQL Server**

- Set up the SQL Server database.
- Execute the project SQL schema.
- Configure the database connection settings.
- Verify Python-to-SQL Server connectivity.

**6. Configure Ollama**

Install Ollama and download the required model:

```bash
ollama pull qwen3:1.7b
```

Run the model:

```bash
ollama run qwen3:1.7b
```

**7. Start the FastAPI backend**

From the backend directory:

```bash
python -m uvicorn main:app --reload
```

**8. Access API documentation**

Open:

```text
http://127.0.0.1:8000/docs
```

> Note: The exact execution commands and configuration may vary depending on the repository structure. Database credentials and local configuration should be supplied separately and must not be committed to GitHub.

## 📈 Evaluation Metrics

The classification model is evaluated using standard machine learning metrics:

| Metric | Purpose |
|---|---|
| Accuracy | Measures overall prediction correctness |
| Precision | Measures how many flagged notices are actually review-required in the labelled dataset |
| Recall | Measures how many review-required notices are identified |
| F1 Score | Balances precision and recall |
| Confusion Matrix | Analyses classification errors |

*Actual evaluation scores should be added after final model evaluation.*

## 🔮 Future Enhancements

- Improve classification performance with additional training data.
- Introduce advanced NLP and transformer-based models.
- Add multilingual campus notice analysis.
- Implement explainable AI techniques.
- Improve detection of phishing and social engineering patterns.
- Add role-based access control.
- Enhance dashboard analytics and reporting.
- Deploy the application to a cloud environment.

## 🎓 Learning Outcomes

This project provides practical experience in:

- Data Engineering and Data Preprocessing.
- Natural Language Processing.
- Supervised Machine Learning.
- Generative AI and Local LLM Integration.
- Relational Database Management.
- REST API Development.
- Frontend and Backend Integration.
- Git and GitHub Version Control.

## 👨‍💻 Project Information

**Project:** Campus CyberGuard – AI-Powered Campus Notice Analysis

**Institution:** Aryan Institute of Engineering and Technology

**Project Category:** Artificial Intelligence / Machine Learning / Cybersecurity

**Internship Progress Report Date:** 24 December 2026

**Project Guidance:**

**Santosh Jena**  
Principal Architect & Delivery Lead  
Netlabs Global IT Services Pvt. Ltd.

## 👨‍💻 Contributors

**Shourya Sharma**  
Data Engineering & SQL / AI-ML Project Development

---

## ⚠️ Disclaimer

Campus CyberGuard is an academic and internship project developed for educational purposes and cybersecurity awareness.

Its predictions are model-generated assessments, not definitive security verdicts. Users should independently verify important institutional communications through official channels.

---

**Built with Python, Machine Learning, Generative AI and a focus on Campus Cybersecurity.**