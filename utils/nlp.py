import math
from textblob import TextBlob

def calculate_trust_score(decision_score: float, is_deceptive: bool) -> int:
    """
    Converts SVM decision function score to a 0-100 Trust Score.
    decision_score > 0 usually means class 1 (Deceptive), < 0 means class 0 (Truthful).
    This function normalizes the score to a 0-100 metric.
    """
    # Sigmoid function for pseudo-probability
    def sigmoid(x):
        return 1 / (1 + math.exp(-x))
    
    prob_deceptive = sigmoid(decision_score)
    prob_truthful = 1 - prob_deceptive
    
    # 0 = 0% trustworthy (100% deceptive), 100 = 100% trustworthy
    trust_score = int(prob_truthful * 100)
    
    # Floor/Ceil adjustments based on prediction to ensure clear bounds
    if is_deceptive and trust_score > 49:
        trust_score = 49
    elif not is_deceptive and trust_score < 50:
        trust_score = 50
        
    return trust_score

def analyze_sentiment(text: str) -> str:
    """
    Returns Positive, Negative, or Neutral sentiment using TextBlob.
    """
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity
    if polarity > 0.1:
        return "Positive"
    elif polarity < -0.1:
        return "Negative"
    else:
        return "Neutral"

def detect_suspicious_phrases(text: str) -> list:
    """
    Detects commonly used suspicious or promotional phrases.
    """
    text_lower = text.lower()
    
    suspicious = [
        "guaranteed", "100% genuine", "earn money", "click here",
        "buy now", "discount", "promo code", "free product",
        "paid review", "honest review for", "in exchange for"
    ]
    
    found = [phrase for phrase in suspicious if phrase in text_lower]
    return found

def get_risk_level(trust_score: int) -> str:
    """
    Returns risk level based on trust score.
    """
    if trust_score <= 40:
        return "High"
    elif trust_score <= 70:
        return "Moderate"
    else:
        return "Low"

def get_trust_badge(trust_score: int) -> str:
    """
    Returns a markdown trust badge based on trust score.
    """
    if trust_score >= 80:
        return "⭐⭐⭐⭐⭐ Highly Trustworthy"
    elif trust_score >= 71:
        return "⭐⭐⭐⭐ Trustworthy"
    elif trust_score >= 41:
        return "⭐⭐⭐ Moderate Trust"
    else:
        return "⭐ Suspicious Review"
