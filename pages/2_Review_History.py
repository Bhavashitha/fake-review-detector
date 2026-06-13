import streamlit as st
import pandas as pd
from utils.ui import set_custom_css
import json

st.set_page_config(page_title="Review History - fakeortrue.ai", page_icon="🕒", layout="wide")
set_custom_css()

st.markdown("<h1 class='hero-title' style='font-size: 2.5rem;'>Review History</h1>", unsafe_allow_html=True)
st.markdown("<p class='hero-subtitle'>Track and export your past review analyses</p>", unsafe_allow_html=True)



if 'history' not in st.session_state or len(st.session_state.history) == 0:
    st.info("No reviews analyzed yet. Head over to the Dashboard to analyze your first review!")
else:
    df_history = pd.DataFrame(st.session_state.history)
    
    # Controls
    c1, c2, c3 = st.columns([2, 1, 1])
    with c1:
        search_term = st.text_input("🔍 Search Reviews", placeholder="Type to search...")
    with c2:
        filter_pred = st.selectbox("Filter by Prediction", ["All", "Truthful", "Deceptive"])
    with c3:
        sort_by = st.selectbox("Sort by", ["Date (Newest)", "Date (Oldest)", "Trust Score (High)", "Trust Score (Low)"])
        
    # Apply Filters
    if search_term:
        df_history = df_history[df_history['Review'].str.contains(search_term, case=False)]
        
    if filter_pred != "All":
        df_history = df_history[df_history['Prediction'] == filter_pred]
        
    # Apply Sort
    if sort_by == "Date (Newest)":
        df_history = df_history.sort_values(by="Date", ascending=False)
    elif sort_by == "Date (Oldest)":
        df_history = df_history.sort_values(by="Date", ascending=True)
    elif sort_by == "Trust Score (High)":
        df_history = df_history.sort_values(by="Trust Score", ascending=False)
    elif sort_by == "Trust Score (Low)":
        df_history = df_history.sort_values(by="Trust Score", ascending=True)
        
    st.markdown(f"**Showing {len(df_history)} records:**")
    st.dataframe(
        df_history, 
        use_container_width=True,
        column_config={
            "Review": st.column_config.TextColumn("Review Text", width="large"),
            "Trust Score": st.column_config.ProgressColumn("Trust Score", format="%d", min_value=0, max_value=100)
        }
    )
    
    st.markdown("---")
    ec1, ec2, ec3 = st.columns([1, 1, 2])
    
    with ec1:
        csv_data = df_history.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="⬇️ Download CSV",
            data=csv_data,
            file_name="fakeortrue_history.csv",
            mime="text/csv",
            use_container_width=True
        )
        
    with ec2:
        json_data = json.dumps(df_history.to_dict(orient="records"), indent=4)
        st.download_button(
            label="⬇️ Export JSON",
            data=json_data,
            file_name="fakeortrue_history.json",
            mime="application/json",
            use_container_width=True
        )
        
    with ec3:
        if st.button("🗑️ Clear History"):
            st.session_state.history = []
            st.rerun()


