import streamlit as st
import plotly.graph_objects as go

def set_custom_css():
    st.markdown("""
        <style>
        /* Base Colors & Typography */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
        
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }

        /* Streamlit overrides for Dark Mode */
        .stApp {
            background-color: #020817;
            color: #f8fafc;
        }
        
        /* Sidebar styling */
        [data-testid="stSidebar"] {
            background-color: #0F172A !important;
            border-right: 1px solid rgba(255, 255, 255, 0.05);
        }
        
        /* Hide top header */
        header {
            visibility: hidden;
        }

        /* Glassmorphism Cards */
        .glass-card {
            background: rgba(15, 23, 42, 0.7);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 16px;
            padding: 24px;
            box-shadow: 0 4px 30px rgba(0, 0, 0, 0.5);
            margin-bottom: 24px;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .glass-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 40px rgba(6, 182, 212, 0.15);
        }

        /* Metric Cards Custom Styling */
        div[data-testid="stMetricValue"] {
            font-size: 2rem !important;
            font-weight: 700 !important;
            color: #06B6D4 !important;
        }
        
        /* Hero Section Gradient */
        .hero-title {
            background: linear-gradient(135deg, #06B6D4 0%, #7C3AED 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-size: 3.5rem;
            font-weight: 800;
            text-align: center;
            margin-bottom: 0.5rem;
        }
        
        .hero-subtitle {
            text-align: center;
            color: #94a3b8;
            font-size: 1.25rem;
            font-weight: 500;
            margin-bottom: 3rem;
        }

        /* Custom Badges */
        .badge {
            padding: 4px 12px;
            border-radius: 9999px;
            font-size: 0.875rem;
            font-weight: 600;
            display: inline-block;
        }
        .badge-success { background: rgba(34, 197, 94, 0.2); color: #22C55E; border: 1px solid rgba(34, 197, 94, 0.3); }
        .badge-warning { background: rgba(245, 158, 11, 0.2); color: #F59E0B; border: 1px solid rgba(245, 158, 11, 0.3); }
        .badge-danger { background: rgba(239, 68, 68, 0.2); color: #EF4444; border: 1px solid rgba(239, 68, 68, 0.3); }


        </style>
    """, unsafe_allow_html=True)

def create_trust_gauge(trust_score: int):
    """
    Creates a Plotly gauge chart for the Trust Score.
    Color rules: 0-40 Red, 41-70 Yellow, 71-100 Green.
    """
    # Determine color based on rules
    if trust_score <= 40:
        bar_color = "#EF4444" # Danger Red
    elif trust_score <= 70:
        bar_color = "#F59E0B" # Warning Yellow
    else:
        bar_color = "#22C55E" # Success Green

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=trust_score,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Trust Score", 'font': {'size': 24, 'color': '#f8fafc'}},
        number={'suffix': "/100", 'font': {'size': 48, 'color': '#f8fafc'}},
        gauge={
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "rgba(255,255,255,0.2)"},
            'bar': {'color': bar_color, 'line': {'color': bar_color, 'width': 2}},
            'bgcolor': "rgba(15, 23, 42, 0.5)",
            'borderwidth': 0,
            'steps': [
                {'range': [0, 40], 'color': 'rgba(239, 68, 68, 0.1)'},
                {'range': [40, 70], 'color': 'rgba(245, 158, 11, 0.1)'},
                {'range': [70, 100], 'color': 'rgba(34, 197, 94, 0.1)'}
            ]
        }
    ))

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={'color': "#f8fafc", 'family': "Inter"},
        height=350,
        margin=dict(l=20, r=20, t=50, b=20)
    )
    
    return fig
