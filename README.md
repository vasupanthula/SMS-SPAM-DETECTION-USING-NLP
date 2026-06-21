# 📱 SMS Spam Detection Using NLP

## 📌 Introduction

Every day, millions of SMS messages are sent worldwide. While many messages are useful and important, a large number of them are spam messages containing advertisements, scams, phishing links, and fraudulent offers.

Manually identifying spam messages is difficult and time-consuming. This project solves that problem by using **Natural Language Processing (NLP)** and **Machine Learning** to automatically classify SMS messages as either **Spam** or **Ham (Legitimate Message)**.

The model analyzes the content of a message, learns patterns from historical data, and predicts whether a new message is suspicious or genuine.

---

## 🎯 Problem Statement

Spam messages have become a major issue in digital communication. These messages:

* Waste users' time
* Spread scams and phishing attacks
* Cause privacy and security risks
* Reduce trust in communication systems

The goal of this project is to build an intelligent system that can automatically detect spam messages with high accuracy.

---

## 💡 Proposed Solution

This project uses NLP techniques to clean and process SMS text data and then trains a Machine Learning model to classify messages.

The system performs the following tasks:

1. Reads SMS message data
2. Cleans and preprocesses the text
3. Converts text into numerical features
4. Trains a Machine Learning model
5. Predicts whether a message is Spam or Ham
6. Displays results through a user-friendly Streamlit interface

---

## 🛠 Technologies Used

### Programming Language

* Python

### Libraries

* Pandas
* NumPy
* Scikit-Learn
* Streamlit
* Joblib
* Regular Expressions (Regex)

### Concepts

* Natural Language Processing (NLP)
* Text Classification
* Machine Learning
* Feature Engineering

---

## 🔄 Project Workflow

### Step 1: Data Collection

The SMS dataset contains thousands of messages labeled as:

* Spam
* Ham

Example:

| Message                     | Label |
| --------------------------- | ----- |
| Win a free iPhone now!      | Spam  |
| Let's meet tomorrow at 5 PM | Ham   |

---

### Step 2: Data Preprocessing

Raw text cannot be directly understood by Machine Learning models.

The following preprocessing steps are performed:

* Convert text to lowercase
* Remove punctuation
* Remove special characters
* Remove extra spaces
* Remove stop words
* Tokenization

Example:

Original Message:

Congratulations!!! You have won ₹50,000.

Processed Message:

congratulations won 50000

---

### Step 3: Feature Extraction

Machine Learning models work with numbers, not text.

The cleaned text is converted into numerical vectors using:

* Count Vectorizer
* TF-IDF Vectorizer

This process transforms words into meaningful numerical representations.

---

### Step 4: Model Training

The processed data is used to train a Logistic Regression model.

The model learns:

* Common spam keywords
* Spam message patterns
* Frequency of suspicious words

Examples:

Spam Keywords:

* Winner
* Prize
* Free
* Congratulations
* Offer

Ham Keywords:

* Meeting
* Call
* Family
* Project
* Schedule

---

### Step 5: Model Evaluation

After training, the model is evaluated using testing data.

Evaluation metrics include:

* Accuracy
* Precision
* Recall
* F1 Score

These metrics help measure the performance of the spam detection system.

---

## 📊 Results

The trained model successfully classifies SMS messages into:

### Spam Example

Input:

Congratulations! You have won ₹25,000 cash. Click here now.

Output:

Spam 🚫

---

### Ham Example

Input:

Hey, are we meeting tomorrow evening?

Output:

Ham ✅

---

## 🌐 Streamlit Web Application

A web-based interface has been developed using Streamlit.

Users can:

* Enter a custom SMS message
* Click Predict
* Instantly view results

This makes the project easy to use even for non-technical users.


---

## 🚀 Installation Guide

### Clone Repository

```bash
git clone https://github.com/vasupanthula/SMS-SPAM-DETECTION-USING-NLP.git
```

### Navigate to Project

```bash
cd SMS-SPAM-DETECTION-USING-NLP
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```

---

## 📂 Project Structure

```text
SMS-SPAM-DETECTION-USING-NLP
│
├── app.py
├── train_model.py
├── train.csv
├── spam_model.pkl
├── requirements.txt
├── README.md
└── images/
```

---

## 🔥 Key Features

✔ Real-Time Spam Detection

✔ NLP-Based Text Processing

✔ Machine Learning Classification

✔ Interactive Web Interface

✔ Easy Deployment

✔ Beginner-Friendly Architecture

✔ Fast Prediction Speed

---

## 🚧 Challenges Faced

During development, several challenges were encountered:

* Handling noisy text data
* Removing unnecessary words
* Selecting suitable features
* Preventing model overfitting
* Improving prediction accuracy

These challenges were addressed through preprocessing and feature engineering techniques.

---

## 📈 Future Enhancements

Future versions of the project may include:

* Deep Learning Models (LSTM)
* BERT-Based NLP Models
* Multi-Language Support
* Mobile Application
* REST API Integration
* Cloud Deployment
* Real-Time SMS Filtering

---

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

* Natural Language Processing
* Text Cleaning Techniques
* Machine Learning Workflow
* Model Training & Evaluation
* Streamlit Development
* Git & GitHub Version Control
* End-to-End Project Deployment

---

## 👨‍💻 About the Developer

I developed this project to strengthen my understanding of Machine Learning and NLP while solving a real-world problem.

This project demonstrates my ability to:

* Build end-to-end ML applications
* Work with real datasets
* Develop user-friendly interfaces
* Deploy practical AI solutions

---

## ⭐ If You Like This Project

Please consider:

⭐ Starring the Repository

🍴 Forking the Repository

📢 Sharing It With Others

Your support is greatly appreciated.
