# AI Resume Screening System

# Overview

This project is a Machine Learning-based Resume Screening System that classifies resumes into job roles using Natural Language Processing (NLP).

It uses TF-IDF vectorization and a Logistic Regression model to predict the most suitable job category for a given resume.

---

# Features

*  Upload resume (PDF)
*  Automatic text extraction
*  Resume classification using ML
*  Real-time prediction using Streamlit UI

---

# Tech Stack

* Python
* Pandas
* Scikit-learn
* Streamlit
* NLP (TF-IDF Vectorizer)

---

##  Project Structure

```
resume_screening_ML/
│
├── data/
│   └── resume_text.csv
│
├── model/
│   ├── model.pkl
│   └── vectorizer.pkl
│
├── src/
│   ├── preprocess.py
│   ├── train.py
│   ├── predict.py
│   └── utils.py
│
├── app.py
├── requirements.txt
└── README.md
```

---

## Dataset

Dataset used: Resume Classification Dataset (Kaggle)

Columns used:

* Resume_str → Input text
* Category → Target label

---

# Installation

```bash
git clone <your-repo-link>
cd resume_screening_ML

python -m venv myenv
myenv\Scripts\activate

pip install -r requirements.txt
```

---

# Train the Model

```bash
python src/train.py
```

---

# Run the Application

```bash
streamlit run app.py
```

---

# Output

* Upload a resume
* Model predicts job role (e.g., Data Scientist, HR, Developer)

---

# How it Works

1. Resume is uploaded (PDF)
2. Text is extracted
3. Text is cleaned (preprocessing)
4. TF-IDF converts text → numerical features
5. Logistic Regression predicts job role

---

# Future Improvements

* Resume scoring system
* Job matching system
* BERT-based NLP model
* Deployment on cloud

---

# Author

Adhithya D

---
