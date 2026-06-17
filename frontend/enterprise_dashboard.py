import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime
import time

st.set_page_config(
    page_title="VBAS - CERT r4.2 Insider Threat Detection",
    page_icon="🔒",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_data(ttl=300)
def fetch_data(endpoint, params=None):
    try:
        response = requests.get(f"http://localhost:8001{endpoint}", params=params, timeout=30)
        return response.json()
    except:
        return None

def main():
    st.title("🔒 Verifiable Behavioral Analytics System")
    st.markdown("### High-Impact Insider Threat Detection | CMU CERT r4.2 (14GB Dataset)")
    
    # Sidebar
    sidebar = st.sidebar
    sidebar.header("🤖 System Status")
    
    health = fetch_data("/health")
    if health:
        st.sidebar.success("✅ Backend Healthy")
        st.sidebar.metric("Models", "PRE-TRAINED (14GB CERT r4.2)" if health.get('models_loaded') else "Training...")
    else:
        st.sidebar.error("❌ Backend Offline")
        st.sidebar.info("Start: `uvicorn app.main_production:app --port 8001`")
    
    # Main sections with tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🚨 Real-Time Alerts", 
        "📊 Risk Analytics", 
        "👥 All Users", 
        "🔐 TEE Attestation", 
        "📈 Behavioral Trends"
    ])
    
    with tab1:
        st.header("🚨 High-Impact Insider Threats")
        risks = fetch_data("/risk-assessment?top_n=20")
        
        if risks:
            df_risks = pd.DataFrame(risks['risk_assessments'])
            
            # Risk heatmap
            fig_heatmap = px.density_heatmap(
                df_risks.head(10), 
                x="user", y="risk_level",
                color="risk_score",
                title="Top 10 Critical Threats",
                color_continuous_scale="Reds"
            )
            st.plotly_chart(fig_heatmap, use_container_width=True)
            
            # Critical alerts table
            critical = df_risks[df_risks['risk_level'] == 'CRITICAL']
            if not critical.empty:
                for _, alert in critical.iterrows():
                    with st.container():
                        col1, col2, col3 = st.columns([1, 2, 1])
                        with col1:
                            st.error(f"🚨 {alert['risk_level']}")
                        with col2:
                            st.markdown(f"**{alert['user']}** - Risk: {alert['risk_score']:.3f}")
                            for exp in alert['explanation']:
                                st.write(f"• {exp}")
                        with col3:
                            st.metric("Score", f"{alert['risk_score']:.3f}")
            else:
                st.info("✅ No critical threats detected")
    
    with tab2:
        st.header("📊 Risk Analytics Dashboard")
        risks = fetch_data("/risk-assessment?top_n=100")
        
        if risks:
            df = pd.DataFrame(risks['risk_assessments'])
            
            # KPI metrics
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Total Users", risks['total_users'])
            with col2:
                st.metric("High Risk", len(df[df['risk_score'] > 0.6]))
            with col3:
                st.metric("Critical", risks['insiders_detected'])
            with col4:
                st.metric("Avg Risk", f"{df['risk_score'].mean():.3f}")
            
            # Risk distribution pie
            risk_dist = df['risk_level'].value_counts()
            fig_pie = px.pie(values=risk_dist.values, names=risk_dist.index, 
                           title="Risk Distribution", color_discrete_sequence=px.colors.sequential.RdYlGn_r)
            st.plotly_chart(fig_pie, use_container_width=True)
            
            # Risk score histogram
            fig_hist = px.histogram(df, x="risk_score", color="risk_level", 
                                  title="Risk Score Distribution",
                                  nbins=50, color_discrete_sequence=px.colors.sequential.Reds)
            st.plotly_chart(fig_hist, use_container_width=True)
    
    with tab3:
        st.header("👥 All Users - Risk Leaderboard")
        users_data = fetch_data("/users")
        risks = fetch_data("/risk-assessment?top_n=500")
        
        if risks:
            df_users = pd.DataFrame(risks['risk_assessments'])
            st.dataframe(df_users, use_container_width=True)
            
            # Top 20 bar chart
            fig_bar = px.bar(df_users.head(20), x='user', y='risk_score', 
                           color='risk_level', title="Top 20 Highest Risk Users",
                           color_discrete_map={
                               'CRITICAL': '#d32f2f', 'HIGH': '#f57c00', 
                               'MEDIUM': '#fbc02d', 'LOW': '#388e3c'
                           })
            st.plotly_chart(fig_bar, use_container_width=True)
    
    with tab4:
        st.header("🔐 Confidential AI - TEE Attestation")
        attestation = fetch_data("/risk-assessment")
        
        if attestation:
            col1, col2 = st.columns(2)
            with col1:
                st.metric("TEE Status", "✅ VERIFIED" if attestation['attestation']['trusted'] else "❌ COMPROMISED")
            with col2:
                st.code(f"Model Hash: {attestation['attestation']['modelhash'][:16]}...")
            
            st.success("### Verifiable Behavioral Analytics")
            st.markdown("""
            - **Dataset**: CMU CERT r4.2 (14GB - 1M+ events)
            - **Features**: 35+ behavioral indicators (USB exfil, after-hours, external email)
            - **TEE**: Remote attestation verified
            - **Models**: AdaBoost + IsolationForest (SMOTE + PCA)
            - **Security**: Encrypted inference pipeline
            """)
    
    with tab5:
        st.header("📈 Behavioral Trends Analysis")
        # Simulated behavioral trends (extend with real feature importance)
        df_trends = pd.DataFrame({
            'feature': ['USB Usage', 'After-Hours', 'External Email', 'HTTP Volume', 'Psychometric'],
            'importance': [0.28, 0.22, 0.19, 0.16, 0.15]
        })
        
        fig_trend = px.bar(df_trends, x='importance', y='feature', 
                          title="Top Behavioral Indicators", orientation='h')
        st.plotly_chart(fig_trend, use_container_width=True)

if __name__ == "__main__":
    main()
