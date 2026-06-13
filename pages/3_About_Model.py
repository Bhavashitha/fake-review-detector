import streamlit as st
from utils.ui import set_custom_css

st.set_page_config(page_title="About Model - fakeortrue.ai", page_icon="🤖", layout="wide")
set_custom_css()

st.markdown("<h1 class='hero-title' style='font-size: 2.5rem;'>About Model</h1>", unsafe_allow_html=True)
st.markdown("<p class='hero-subtitle'>Technical specifications of the Fake Review Detector AI</p>", unsafe_allow_html=True)



col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 📄 Model Card")
    st.markdown("""
    **Model Name:** FakeOrTrue Review Detector  
    **Algorithm:** Support Vector Machine (LinearSVC)  
    **Feature Engineering:** TF-IDF Vectorization  
    **Validation Strategy:** Stratified 5-Fold Cross Validation  
    **Dataset Used:** Deceptive Opinion Spam Dataset  
    """)
    
    st.markdown("### 🔧 Preprocessing Pipeline")
    st.markdown("""
    1. **Lowercasing**: All text is converted to lowercase.
    2. **URL Removal**: `http://` and `https://` links are stripped.
    3. **Digit Removal**: All numeric characters are removed.
    4. **Punctuation Removal**: Standard punctuation is eliminated.
    5. **Whitespace Normalization**: Extra spaces are collapsed into a single space.
    6. **TF-IDF**: Extracts top features to build a vocabulary of term frequencies weighted by inverse document frequencies.
    """)

with col2:
    st.markdown("### 📊 Verified Performance")
    
    st.success("**Accuracy:** 89.06%")
    st.info("**Precision:** 89.00%")
    st.info("**Recall:** 89.00%")
    st.info("**F1 Score:** 89.00%")
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 🛡️ Core Capabilities")
    st.markdown("""
    - Linear text separation
    - Robust generalization
    - Confidence scoring via Decision Function distance mapping
    """)


