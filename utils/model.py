import os
import re
import string
import joblib
import streamlit as st

def clean_text(text: str) -> str:
    """
    Cleans the input text identical to the training script.
    """
    text = str(text).lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"\d+", "", text)
    text = text.translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"\s+", " ", text)
    return text.strip()

@st.cache_resource
def load_model():
    """
    Loads the fake review detection SVM model.
    """
    # Attempt to locate the model
    base_dir = os.path.dirname(os.path.dirname(__file__))
    model_path = os.path.join(base_dir, "models", "fake_review_model.pkl")
    
    if not os.path.exists(model_path):
        # Fallback
        model_path = "models/fake_review_model.pkl"
        
    try:
        return joblib.load(model_path)
    except Exception as e:
        print(f"Error loading model: {e}")
        return None

def predict_review(model, text: str):
    """
    Takes a loaded model and raw text.
    Returns the prediction class and decision score.
    """
    cleaned_text = clean_text(text)
    prediction = model.predict([cleaned_text])[0]
    decision_score = model.decision_function([cleaned_text])[0]
    
    return prediction, decision_score
