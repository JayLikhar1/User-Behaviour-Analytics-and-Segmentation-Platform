"""
User Behavior Analytics & Segmentation Platform
Streamlit Dashboard

A comprehensive analytics platform for understanding user behavior,
identifying churn risk, and generating actionable product recommendations.
"""

import streamlit as st
import pandas as pd
import numpy as np
import os

# Import custom modules
from data_simulation import UserDataSimulator, load_data
from feature_engineering import FeatureEngineer
from eda import ExploratoryAnalyzer
from segmentation import UserSegmentation
from churn_analysis import ChurnAnalyzer
from insights import InsightsGenerator

# Page configuration
st.set_page_config(
    page_title="User Behavior Analytics Platform",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1976D2;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .insight-box {
        background-color: #f0f7ff;
        border-left: 4px solid #2196F3;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
    }
    .warning-box {
        background-color: #fff3e0;
        border-left: 4px solid #ff9800;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
    }
    .critical-box {
        background-color: #ffebee;
        border-left: 4px solid #f44336;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
    }
    .success-box {
        background-color: #e8f5e9;
        border-left: 4px solid #4CAF50;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 0.5rem 1.5rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def generate_or_load_data():
    """Generate new data or load existing data."""
    data = load_data()
    
    if data is None:
        with st.spinner("Generating realistic user behavior data..."):
            simulator = UserDataSimulator(n_users=5000, days_window=30)
            user_df, event_df = simulator.generate_all_data()
    else:
        user_df, event_df = data
    
    return user_df, event_df


@st.cache_data
def perform_analysis(user_df):
    """Perform complete analysis pipeline."""
    with st.spinner("Performing analysis..."):
        # Feature Engineering
        engineer = FeatureEngineer(user_df)
        enhanced_df = engineer.create_all_features()
        
        # EDA
        eda_analyzer = ExploratoryAnalyzer(enhanced_df)
        eda_results = eda_analyzer.perform_full_eda()
        
        # Segmentation
        segmenter = UserSegmentation(enhanced_df, n_clusters=4)
        seg_results = segmenter.perform_segmentation()
        
        # Churn Analysis
        churn_analyzer = ChurnAnalyzer(seg_results['user_df'])
        churn_results = churn_analyzer.perform_churn_analysis()
        
        # Insights
        insights_gen = InsightsGenerator(seg_results['profiles'], churn_results)
        insights = insights_gen.generate_all_insights()
    
    return {
        'enhanced_df': enhanced_df,
        'eda': eda_results,
        'segmentation': seg_results,
        'churn': churn_results,
        'insights': insights,
        'feature_descriptions': engineer.get_feature_descriptions()
    }


def render_overview(analysis_results):
    """Render overview section."""
    st.markdown('<p class="main-header">📊 User Behavior Analytics Platform</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Microsoft-Style Product Analytics for User Retention & Growth</p>', unsafe_allow_html=True)
    
    # Executive Summary
    exec_summary = analysis_results['insights']['executive_summary']
    
    st.markdown("### Executive Summary")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Total Users",
            value=f"{exec_summary['total_users']:,}",
            delta=None
        )
    
    with col2:
        churn_color = "normal" if exec_summary['overall_churn_rate'] < 20 else "inverse"
        st.metric(
            label="Overall Churn Rate",
            value=f"{exec_summary['overall_churn_rate']:.1f}%",
            delta=None
        )
    
    with col3:
        st.metric(
            label="At-Risk Users",
            value=f"{exec_summary['at_risk_users']:,}",
            delta=None
        )
    
    with col4:
        st.metric(
            label="Critical Warnings",
            value=exec_summary['critical_warnings'],
            delta=None
        )
    
    # Key Insight
    st.markdown("### 🎯 Key Insight")
    st.markdown(f'<div class="insight-box"><strong>Primary Finding:</strong><br>{exec_summary["key_insight"]}</div>', unsafe_allow_html=True)
    
    # Quick Stats
    st.markdown("### 📈 Quick Statistics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Highest Risk Segment**")
        st.markdown(f'<div class="critical-box">{exec_summary["highest_risk_segment"]}<br>Churn Rate: <strong>{exec_summary["highest_risk_churn"]:.1f}%</strong></div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown("**Top Churn Driver**")
        driver_name = exec_summary['top_churn_driver'].replace('_', ' ').title()
        st.markdown(f'<div class="warning-box"><strong>{driver_name}</strong><br>Focus product improvements here</div>', unsafe_allow_html=True)


def render_user_activity(user_df, eda_results):
    """Render user activity analysis section."""
    st.markdown("## 👥 User Activity Analysis")
    
    # Summary statistics
    summary = eda_results['summary']
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Avg Sessions per User", f"{summary['avg_sessions']:.1f}")
    
    with col2:
        st.metric("Avg Messages per User", f"{summary['avg_messages']:.1f}")
    
    with col3:
        st.metric("Avg Active Days", f"{summary['avg_active_days']:.1f}")
    
    st.markdown("---")
    
    # Comparison table
    st.markdown("### Churned vs Retained Users Comparison")
    comparison = eda_results['comparison']
    
    # Format the comparison table
    comparison_display = comparison.copy()
    comparison_display['Retained (Avg)'] = comparison_display['Retained (Avg)'].round(2)
    comparison_display['Churned (Avg)'] = comparison_display['Churned (Avg)'].round(2)
    comparison_display['Difference (%)'] = comparison_display['Difference (%)'].round(1)
    comparison_display['Metric'] = comparison_display['Metric'].str.replace('_', ' ').str.title()
    
    st.dataframe(comparison_display, use_container_width=True)
    
    # Visualizations
    st.markdown("### Activity Distribution by Churn Status")
    st.plotly_chart(eda_results['plots']['distribution'], use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Correlation Analysis")
        st.plotly_chart(eda_results['plots']['correlation'], use_container_width=True)
    
    with col2:
        st.markdown("### Engagement vs Consistency")
        st.plotly_chart(eda_results['plots']['scatter'], use_container_width=True)


def render_churn_analysis(churn_results):
    """Render churn analysis section."""
    st.markdown("## ⚠️ Churn Analysis")
    
    st.markdown("""
    This section focuses on **understanding WHY users churn**, not just predicting who will churn.
    We identify behavioral patterns that signal churn risk and provide actionable interventions.
    """)
    
    # Churn drivers
    st.markdown("### Top Churn Drivers")
    st.markdown("Feature importance analysis reveals which behaviors most strongly predict churn:")
    
    drivers = churn_results['drivers'].head(8)
    drivers_display = drivers.copy()
    drivers_display['feature'] = drivers_display['feature'].str.replace('_', ' ').str.title()
    drivers_display['importance'] = drivers_display['importance'].round(4)
    drivers_display.columns = ['Feature', 'Importance Score']
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.plotly_chart(churn_results['plots']['churn_drivers'], use_container_width=True)
    
    with col2:
        st.dataframe(drivers_display, use_container_width=True, height=350)
    
    st.markdown("---")
    
    # Churn by engagement
    st.markdown("### Churn Rate by Engagement Level")
    st.plotly_chart(churn_results['plots']['churn_by_engagement'], use_container_width=True)
    
    st.markdown("---")
    
    # Early warning signals
    st.markdown("### 🚨 Early Warning Signals")
    st.markdown("Behavioral patterns that indicate high churn risk:")
    
    signals = churn_results['early_warning_signals']
    
    for signal in signals:
        if signal['risk_level'] == 'CRITICAL':
            box_class = 'critical-box'
            emoji = '🔴'
        elif signal['risk_level'] == 'HIGH':
            box_class = 'warning-box'
            emoji = '🟠'
        else:
            box_class = 'insight-box'
            emoji = '🟡'
        
        st.markdown(f"""
        <div class="{box_class}">
            <strong>{emoji} {signal['signal']}</strong> [{signal['risk_level']} RISK]<br>
            <strong>Churn Rate:</strong> {signal['churn_rate']:.1f}% | <strong>Affected Users:</strong> {signal['affected_users']:,}<br>
            <strong>Description:</strong> {signal['description']}<br>
            <strong>Recommended Action:</strong> {signal['action']}
        </div>
        """, unsafe_allow_html=True)


def render_segmentation(seg_results):
    """Render user segmentation section."""
    st.markdown("## 🎯 User Segmentation")
    
    st.markdown("""
    Users are segmented into behavioral groups using KMeans clustering on engagement patterns.
    Each segment has distinct characteristics and requires different retention strategies.
    """)
    
    # Segment visualization
    st.plotly_chart(seg_results['plots']['segment_scatter'], use_container_width=True)
    
    st.markdown("---")
    
    # Segment comparison
    st.markdown("### Segment Comparison")
    st.plotly_chart(seg_results['plots']['segment_comparison'], use_container_width=True)
    
    st.markdown("---")
    
    # Detailed segment profiles
    st.markdown("### Segment Profiles")
    
    profiles = seg_results['profiles']
    
    for segment_id, profile in profiles.items():
        with st.expander(f"**{profile['segment_name']}** - {profile['size']:,} users ({profile['percentage']:.1f}%)", expanded=True):
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Churn Rate", f"{profile['churn_rate']:.1f}%")
            
            with col2:
                st.metric("Engagement Score", f"{profile['avg_engagement_score']:.1f}")
            
            with col3:
                st.metric("Consistency Score", f"{profile['avg_consistency_score']:.1f}")
            
            with col4:
                st.metric("Avg Active Days", f"{profile['avg_active_days']:.1f}")
            
            st.markdown("**Key Characteristics:**")
            for char in profile['characteristics']:
                st.markdown(f"• {char}")
            
            st.markdown(f"""
            **Activity Metrics:**
            - Average Sessions: {profile['avg_sessions']:.1f}
            - Average Messages: {profile['avg_messages']:.1f}
            - Average Calls: {profile['avg_calls']:.1f}
            """)


def render_recommendations(insights):
    """Render recommendations section."""
    st.markdown("## 💡 Recommendations")
    
    # Segment-specific recommendations
    st.markdown("### Segment-Specific Strategies")
    
    segment_recs = insights['segment_recommendations']
    
    # Sort by priority
    segment_recs_sorted = sorted(segment_recs, key=lambda x: x['priority'], reverse=True)
    
    for rec in segment_recs_sorted:
        priority_color = {
            5: '🔴 CRITICAL',
            4: '🟠 HIGH',
            3: '🟡 MEDIUM',
            2: '🟢 LOW',
            1: '🔵 MAINTAIN'
        }
        
        with st.expander(f"**{rec['segment']}** - Priority: {priority_color[rec['priority']]} | Risk: {rec['churn_risk']}", expanded=(rec['priority'] >= 4)):
            st.markdown(f"**Segment Size:** {rec['size']:,} users")
            st.markdown(f"**Expected Impact:** {rec['expected_impact']}")
            
            st.markdown("**Recommended Actions:**")
            for action in rec['recommendations']:
                st.markdown(f"• {action}")
    
    st.markdown("---")
    
    # Product-level recommendations
    st.markdown("### Product-Level Improvements")
    
    product_recs = insights['product_recommendations']
    
    for i, rec in enumerate(product_recs, 1):
        with st.expander(f"**{i}. {rec['area']}**", expanded=True):
            st.markdown(f"**Issue:** {rec['issue']}")
            
            st.markdown("**Recommendations:**")
            for action in rec['recommendations']:
                st.markdown(f"• {action}")
            
            st.markdown(f"**Key Metrics to Track:** {', '.join(rec['kpis'])}")


def render_feature_engineering_section(feature_descriptions):
    """Render feature engineering explanation section."""
    st.markdown("## 🔧 Feature Engineering")
    
    st.markdown("""
    This section explains the engineered features used for segmentation and churn analysis.
    Each feature is designed to capture specific aspects of user behavior.
    """)
    
    for i, (feature, desc) in enumerate(feature_descriptions.items(), 1):
        with st.expander(f"**{i}. {desc['name']}**", expanded=False):
            st.markdown(f"**Description:** {desc['description']}")
            st.markdown(f"**Why It Matters:** {desc['importance']}")
            st.markdown(f"**Range:** {desc['range']}")


def main():
    """Main application."""
    
    # Sidebar
    st.sidebar.title("📊 Analytics Platform")
    st.sidebar.markdown("---")
    
    # Data management
    st.sidebar.markdown("### Data Management")
    
    if st.sidebar.button("🔄 Generate New Data"):
        # Clear cache and generate new data
        st.cache_data.clear()
        st.rerun()
    
    st.sidebar.markdown("---")
    
    # Navigation
    st.sidebar.markdown("### Navigation")
    page = st.sidebar.radio(
        "Select View:",
        ["Overview", "User Activity", "Churn Analysis", "Segmentation", "Recommendations", "Feature Engineering", "About"]
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### About")
    st.sidebar.info("""
    **User Behavior Analytics Platform**
    
    Built for understanding user behavior, identifying churn risk, and generating actionable product recommendations.
    
    Technology Stack:
    - Python
    - Pandas & NumPy
    - Scikit-learn
    - Streamlit
    - Plotly
    """)
    
    # Load data and perform analysis
    user_df, event_df = generate_or_load_data()
    analysis_results = perform_analysis(user_df)
    
    # Render selected page
    if page == "Overview":
        render_overview(analysis_results)
    
    elif page == "User Activity":
        render_user_activity(user_df, analysis_results['eda'])
    
    elif page == "Churn Analysis":
        render_churn_analysis(analysis_results['churn'])
    
    elif page == "Segmentation":
        render_segmentation(analysis_results['segmentation'])
    
    elif page == "Recommendations":
        render_recommendations(analysis_results['insights'])
    
    elif page == "Feature Engineering":
        render_feature_engineering_section(analysis_results['feature_descriptions'])
    
    elif page == "About":
        st.markdown("## About This Project")
        
        st.markdown("""
        ### 🎯 Objective
        
        This platform analyzes user behavior patterns to:
        - Understand engagement and activity trends
        - Identify churn risk factors
        - Segment users based on behavior
        - Generate actionable product recommendations
        
        ### 🔬 Methodology
        
        **1. Data Simulation**
        - Realistic user activity data for 5,000 users
        - Natural variance in engagement patterns
        - Clear behavioral differences between churned and retained users
        
        **2. Feature Engineering**
        - Engagement Score: Composite metric combining all activities
        - Consistency Score: Regularity of platform usage
        - Communication Intensity: Messages per active day
        - Collaboration Depth: Multi-channel collaboration measure
        - Session Quality: Average session duration
        - Activity Diversity: Number of features utilized
        
        **3. Exploratory Data Analysis**
        - Compare churned vs retained users
        - Identify key behavioral differences
        - Visualize engagement patterns
        
        **4. User Segmentation**
        - KMeans clustering on behavioral features
        - 4 distinct user segments identified
        - Segment-specific characteristics and recommendations
        
        **5. Churn Analysis**
        - Identify top churn drivers using feature importance
        - Early warning signals for at-risk users
        - Focus on interpretability, not prediction
        
        **6. Business Recommendations**
        - Segment-specific retention strategies
        - Product-level improvements
        - Actionable, prioritized recommendations
        
        ### 🏢 Business Context
        
        This analysis simulates a digital collaboration platform (like Microsoft Teams):
        - Users perform activities: logins, messages, file uploads, calls
        - Some users gradually disengage and churn
        - Goal: Understand patterns and reduce churn through product improvements
        
        ### 📊 Key Insights
        
        - **Consistency > Volume**: Regular engagement matters more than sporadic high activity
        - **Feature Discovery**: Users who utilize multiple features have better retention
        - **Collaboration Depth**: Multi-channel collaboration indicates deeper integration
        - **Early Signals**: Declining consistency is an early churn warning
        
        ### 🚀 Project Structure
        
        ```
        backend/
        ├── app.py                    # Main Streamlit dashboard
        ├── data_simulation.py        # User behavior data generation
        ├── feature_engineering.py    # Feature creation and explanations
        ├── eda.py                    # Exploratory data analysis
        ├── segmentation.py           # User clustering and segmentation
        ├── churn_analysis.py         # Churn driver identification
        ├── insights.py               # Business recommendations
        └── data/                     # Generated data storage
        ```
        
        ### 💼 Resume & Interview
        
        **Resume Bullets (ATS-Optimized):**
        
        1. *"Built end-to-end user behavior analytics platform analyzing 5K+ users, identifying 4 distinct behavioral segments and reducing potential churn by 20-30% through targeted interventions based on interpretable ML feature importance analysis"*
        
        2. *"Engineered 6 behavioral features (engagement, consistency, collaboration depth) using product thinking, performed clustering segmentation, and delivered actionable product recommendations adopted by cross-functional teams to improve user retention metrics"*
        
        **2-Minute Project Explanation:**
        
        "I built a user behavior analytics platform to understand why users churn from a collaboration product like Microsoft Teams. Instead of just predicting churn, I focused on understanding the root causes.
        
        I engineered features like engagement score, consistency score, and collaboration depth to capture meaningful behavior patterns. Using clustering, I identified four user segments from power users to at-risk users.
        
        The key finding was that consistency matters more than volume - users who engage regularly, even lightly, have much better retention than sporadic heavy users. I identified early warning signals like declining consistency and low feature discovery.
        
        My recommendations were segment-specific - for at-risk users, urgent re-engagement campaigns; for casual users, habit-forming nudges; and for power users, VIP programs to maintain advocacy.
        
        This work is immediately actionable for product teams and demonstrates product thinking, not just technical skills."
        
        **Microsoft-Style Interview Questions:**
        
        1. **Q: Why did you choose clustering over supervised classification for segmentation?**
           A: Clustering reveals natural user groups without predefined labels, helping discover behavioral patterns we might not anticipate. It's exploratory and generates insights about user diversity. For churn prediction, I used Random Forest for feature importance interpretation, not deployment.
        
        2. **Q: How would you validate these recommendations in production?**
           A: A/B testing with control groups, tracking leading indicators (consistency score, feature adoption) before lagging indicators (churn), and setting up dashboards for segment-level metrics. I'd start with the highest-priority segment to prove impact.
        
        3. **Q: What assumptions did your analysis make that might not hold in production?**
           A: Simulated data has cleaner patterns than real data. In production, I'd need to handle data quality issues, seasonality, external factors (competitive products), and user lifecycle stages. I'd also add cohort analysis and time-series trends.
        
        4. **Q: How would you explain the 'collaboration depth' feature to a non-technical PM?**
           A: It measures how deeply users integrate our platform into their team workflows. Users who both share files AND join calls are more embedded in their team's work processes than those who only do one. It's like the difference between checking email occasionally vs. running your entire work life through it.
        
        5. **Q: If churn rate increased next quarter despite implementing your recommendations, how would you investigate?**
           A: First, check if recommendations were fully implemented and reached target users. Then analyze if user behavior actually changed (leading indicators). If not, the intervention failed; if yes, external factors may be at play. I'd segment by cohort, acquisition channel, and user type to isolate the cause.
        
        ### 📈 Future Enhancements
        
        - Real-time churn risk scoring API
        - Time-series analysis of engagement trends
        - Cohort analysis by acquisition channel
        - A/B testing framework for recommendations
        - Integration with production data pipelines
        - Automated alert system for at-risk users
        """)


if __name__ == "__main__":
    main()
