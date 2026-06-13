# fakeortrue.ai - Trust Intelligence Platform

**AI-Powered Fake Review Detection & Trust Intelligence Platform**

fakeortrue.ai is a polished, investor-ready SaaS application designed to help customers and platforms identify deceptive product reviews and make trustworthy purchasing decisions.

## 🚀 Features

- **Review Analyzer Dashboard**: Instantly paste reviews to receive an Authenticity Assessment, Trust Score, Sentiment Analysis, and Risk Level.
- **Trust Visualization**: Interactive Plotly gauge charts providing a clear, color-coded 0-100 Trust Score.
- **AI Insights Pipeline**: Extracts suspicious phrases, promotional language, and linguistic anomalies using a rule-based NLP pipeline built on `TextBlob`.
- **Analytics & History**: Track session history, export data to JSON/CSV, and view dataset distributions via interactive Plotly charts.
- **Dark-Mode Premium UI**: Built with Streamlit but heavily customized with a glassmorphism theme, gradient text, and responsive custom CSS.

## 🧠 Machine Learning Engine

- **Algorithm**: Support Vector Machine (LinearSVC)
- **Feature Engineering**: TF-IDF Vectorization
- **Dataset**: Deceptive Opinion Spam Dataset (1600 Truthful vs Deceptive Reviews)
- **Validation**: Stratified 5-Fold Cross Validation
- **Performance**: 
  - Accuracy: 89.06%
  - Precision: 89.00%
  - Recall: 89.00%
  - F1 Score: 89.00%

## 🛠️ Tech Stack

- **Frontend & Routing**: Streamlit
- **Data Visualization**: Plotly
- **Data Processing**: Pandas, NumPy
- **Machine Learning**: Scikit-learn, Joblib
- **NLP & Sentiment**: TextBlob

## 📁 Project Structure

```
fake-review-detector/
├── app.py                      # Main Entrypoint & Dashboard
├── pages/
│   ├── 1_Analytics.py          # Dataset & Model Analytics
│   ├── 2_Review_History.py     # Session history & Data Export
│   └── 3_About_Model.py        # Model technical specifications
│
├── utils/
│   ├── model.py                # Model caching and inference
│   ├── nlp.py                  # TextBlob sentiment and risk scoring
│   └── ui.py                   # Custom CSS and Plotly components
│
├── data/
│   └── deceptive-opinion.csv   # Training dataset
├── models/
│   └── fake_review_model.pkl   # Pre-trained SVM Pipeline
├── train.py                    # Script to retrain the SVM
└── requirements.txt            # Python dependencies
```

## 💻 Quick Start

### 1. Install Dependencies
Ensure you have Python 3.10+ installed.
```bash
pip install -r requirements.txt
python -m textblob.download_corpora
```

### 2. Run the Application
```bash
streamlit run app.py
```

The application will launch in your default web browser at `http://localhost:8501`.

## 📜 License
MIT License
