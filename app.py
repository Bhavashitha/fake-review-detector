import streamlit as st
import time
import pandas as pd
from datetime import datetime

# Page Configuration
st.set_page_config(
    page_title="fakeortrue.ai - Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.ui import set_custom_css, create_trust_gauge
from utils.model import load_model, predict_review
from utils.nlp import (
    calculate_trust_score, 
    analyze_sentiment, 
    detect_suspicious_phrases,
    get_risk_level,
    get_trust_badge
)

# Apply custom CSS
set_custom_css()

# Initialize Session State for History
if 'history' not in st.session_state:
    st.session_state.history = []

# Hero Section
st.markdown("<h1 class='hero-title'>fakeortrue.ai</h1>", unsafe_allow_html=True)
st.markdown("<p class='hero-subtitle'>AI-Powered Fake Review Detection & Trust Intelligence Platform</p>", unsafe_allow_html=True)

# Load Model
model = load_model()

# Dashboard Content
st.markdown("### 📝 Review Analyzer")

# Create a placeholder in session state for text input to allow external updates
if 'review_text_input' not in st.session_state:
    st.session_state.review_text_input = ""

review_input = st.text_area(
    "Review Text", 
    value=st.session_state.review_text_input,
    placeholder="Paste a product review here...", 
    height=150,
    label_visibility="collapsed"
)

# Buttons row
col1, col2, col3, col4 = st.columns([2, 1, 1, 1])

with col1:
    analyze_btn = st.button("✨ Analyze Review", type="primary", use_container_width=True)
with col2:
    if st.button("🗑️ Clear", use_container_width=True):
        st.session_state.review_text_input = ""
        st.rerun()
with col3:
    if st.button("Load Genuine", use_container_width=True):
        st.session_state.review_text_input = "I stayed at this hotel for three nights and the experience was wonderful. The room was exceptionally clean, the staff at the front desk was very polite, and the breakfast buffet had a great selection of fresh fruits and pastries. Highly recommend for families."
        st.rerun()
with col4:
    if st.button("Load Fake", use_container_width=True):
        st.session_state.review_text_input = "Wow this is the best product ever! 100% genuine and guaranteed to work! I bought it and immediately earned money. Click here to buy now and use promo code for a discount! Highly recommend everyone to buy this right now!"
        st.rerun()

if analyze_btn:
    if not review_input.strip():
        st.warning("Please enter a review to analyze.")
    elif model is None:
        st.error("Error: Could not load the ML model. Ensure it exists in `models/fake_review_model.pkl`.")
    else:
        # Processing Timeline Simulation
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        timeline_steps = [
            "Cleaning Review...",
            "Extracting Features...",
            "Running Model...",
            "Computing Trust Score...",
            "Generating Insights..."
        ]
        
        for i, step in enumerate(timeline_steps):
            status_text.markdown(f"**{step}**")
            progress_bar.progress((i + 1) * 20)
            time.sleep(0.3)
            
        status_text.empty()
        progress_bar.empty()
        
        # Analysis Logic
        prediction, decision_score = predict_review(model, review_input)
        is_deceptive = (prediction == 1)
        
        trust_score = calculate_trust_score(decision_score, is_deceptive)
        sentiment = analyze_sentiment(review_input)
        risk_level = get_risk_level(trust_score)
        suspicious_phrases = detect_suspicious_phrases(review_input)
        
        pred_label = "Deceptive" if is_deceptive else "Truthful"
        
        word_count = len(review_input.split())
        char_count = len(review_input)
        reading_time = max(1, round(word_count / 200)) # Avg 200 wpm
        
        # Save to history
        st.session_state.history.append({
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Review": review_input,
            "Prediction": pred_label,
            "Trust Score": trust_score,
            "Sentiment": sentiment,
            "Risk Level": risk_level
        })
        
        # --- RESULTS SECTION ---
        st.markdown("---")
        st.markdown("## Analysis Results")
        
        # Metrics Row
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Prediction", pred_label)
        m2.metric("Trust Score", f"{trust_score}/100")
        m3.metric("Sentiment", sentiment)
        m4.metric("Risk Level", risk_level)
        
        # Visuals Row
        v1, v2 = st.columns([1, 1])
        
        with v1:
            st.plotly_chart(create_trust_gauge(trust_score), use_container_width=True)
            
        with v2:
            st.markdown("### 🧠 AI Insights")
            
            # Authenticity
            if is_deceptive:
                st.markdown(f"<span class='badge badge-danger'>Authenticity: Flagged as Deceptive</span>", unsafe_allow_html=True)
            else:
                st.markdown(f"<span class='badge badge-success'>Authenticity: Verified Truthful</span>", unsafe_allow_html=True)
            
            # Trust Badge
            st.markdown(f"**Trust Rating:** {get_trust_badge(trust_score)}")
            
            # Suspicious Phrases
            if suspicious_phrases:
                st.markdown("**Suspicious/Promotional Language Detected:**")
                for phrase in suspicious_phrases:
                    st.markdown(f"- `{phrase}`")
            else:
                st.markdown("**Language Check:** No promotional language detected.")
                
            # Stats
            st.markdown("---")
            st.markdown(f"**Word Count:** {word_count} | **Chars:** {char_count} | **Read Time:** {reading_time} min")
            
            # Recommendation
            st.markdown("---")
            st.markdown("#### 💡 Recommendation")
            if trust_score >= 70:
                st.success("This review exhibits characteristics of a genuine customer experience. It is likely safe to trust.")
            elif trust_score >= 40:
                st.warning("This review has mixed signals. Read carefully and look for other verifying sources.")
            else:
                st.error("This review matches patterns of generated or deceptive spam. Do not base purchasing decisions on this review.")
