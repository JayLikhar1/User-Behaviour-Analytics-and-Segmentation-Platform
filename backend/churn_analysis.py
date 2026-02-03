"""
Churn Analysis Module

Analyzes churn drivers and identifies early warning signals.
Focuses on interpretability rather than black-box prediction.
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from sklearn.ensemble import RandomForestClassifier


class ChurnAnalyzer:
    """
    Analyze churn patterns and identify key drivers.
    
    Focus: Understanding WHY users churn, not just WHO will churn.
    """
    
    def __init__(self, user_df):
        """
        Initialize churn analyzer.
        
        Args:
            user_df: DataFrame with user features and churn labels
        """
        self.user_df = user_df.copy()
        self.churn_drivers = []
        self.early_warning_signals = []
    
    def analyze_churn_by_metric(self):
        """
        Analyze churn rates across different metric ranges.
        
        Returns:
            Dictionary of churn rates by metric
        """
        df = self.user_df
        
        metrics = {
            'engagement_score': [0, 25, 50, 75, 100],
            'consistency_score': [0, 25, 50, 75, 100],
            'total_sessions': [0, 5, 15, 30, 100],
            'days_active_last_30': [0, 7, 14, 21, 30]
        }
        
        churn_by_metric = {}
        
        for metric, bins in metrics.items():
            df['metric_bin'] = pd.cut(df[metric], bins=bins, include_lowest=True)
            churn_rates = df.groupby('metric_bin', observed=True)['churned'].agg(['mean', 'count'])
            churn_by_metric[metric] = churn_rates
        
        return churn_by_metric
    
    def identify_churn_drivers(self):
        """
        Identify top drivers of churn using feature importance.
        
        Returns:
            DataFrame with feature importance scores
        """
        df = self.user_df
        
        # Select features
        feature_cols = [
            'engagement_score', 'consistency_score',
            'communication_intensity', 'collaboration_depth',
            'session_quality', 'activity_diversity',
            'total_sessions', 'days_active_last_30'
        ]
        
        X = df[feature_cols].fillna(0)
        y = df['churned']
        
        # Train random forest for interpretability
        rf = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=5)
        rf.fit(X, y)
        
        # Get feature importance
        importance_df = pd.DataFrame({
            'feature': feature_cols,
            'importance': rf.feature_importances_
        }).sort_values('importance', ascending=False)
        
        # Store top drivers
        self.churn_drivers = importance_df.to_dict('records')
        
        return importance_df
    
    def identify_early_warning_signals(self):
        """
        Identify behavioral patterns that indicate churn risk.
        
        Returns:
            List of early warning signals
        """
        df = self.user_df
        
        signals = []
        
        # Signal 1: Low consistency
        low_consistency_threshold = 30
        low_cons_users = df[df['consistency_score'] < low_consistency_threshold]
        low_cons_churn = low_cons_users['churned'].mean()
        
        if low_cons_churn > 0.4:
            signals.append({
                'signal': 'Low Consistency (<30% active days)',
                'risk_level': 'HIGH',
                'churn_rate': low_cons_churn * 100,
                'affected_users': len(low_cons_users),
                'description': 'Users not forming a habit with the platform',
                'action': 'Implement re-engagement campaigns and habit-forming nudges'
            })
        
        # Signal 2: Declining engagement
        low_engagement_threshold = 25
        low_eng_users = df[df['engagement_score'] < low_engagement_threshold]
        low_eng_churn = low_eng_users['churned'].mean()
        
        if low_eng_churn > 0.5:
            signals.append({
                'signal': 'Low Engagement Score (<25)',
                'risk_level': 'CRITICAL',
                'churn_rate': low_eng_churn * 100,
                'affected_users': len(low_eng_users),
                'description': 'Overall activity levels too low to maintain retention',
                'action': 'Priority intervention: personalized onboarding or value demonstration'
            })
        
        # Signal 3: Single-channel users
        single_channel_users = df[df['activity_diversity'] <= 1]
        single_channel_churn = single_channel_users['churned'].mean()
        
        if single_channel_churn > 0.3:
            signals.append({
                'signal': 'Single-Channel Usage',
                'risk_level': 'MEDIUM',
                'churn_rate': single_channel_churn * 100,
                'affected_users': len(single_channel_users),
                'description': 'Users not discovering full platform value',
                'action': 'Feature education campaigns and cross-feature nudges'
            })
        
        # Signal 4: No collaboration
        no_collab_users = df[df['collaboration_depth'] < 1]
        no_collab_churn = no_collab_users['churned'].mean()
        
        if no_collab_churn > 0.35:
            signals.append({
                'signal': 'Minimal Collaboration',
                'risk_level': 'MEDIUM',
                'churn_rate': no_collab_churn * 100,
                'affected_users': len(no_collab_users),
                'description': 'Not participating in team collaboration',
                'action': 'Encourage team features through guided workflows'
            })
        
        # Signal 5: Short sessions
        short_session_threshold = 15
        short_session_users = df[df['session_quality'] < short_session_threshold]
        short_session_churn = short_session_users['churned'].mean()
        
        if short_session_churn > 0.3:
            signals.append({
                'signal': 'Brief Sessions (<15 min)',
                'risk_level': 'MEDIUM',
                'churn_rate': short_session_churn * 100,
                'affected_users': len(short_session_users),
                'description': 'Not spending enough time to accomplish meaningful work',
                'action': 'Improve in-app workflows and reduce friction'
            })
        
        self.early_warning_signals = signals
        return signals
    
    def create_churn_driver_plot(self):
        """
        Create visualization of churn drivers.
        
        Returns:
            Plotly figure
        """
        importance_df = self.identify_churn_drivers()
        
        fig = go.Figure(go.Bar(
            x=importance_df['importance'],
            y=[f.replace('_', ' ').title() for f in importance_df['feature']],
            orientation='h',
            marker_color='#2196F3'
        ))
        
        fig.update_layout(
            title="Churn Drivers: Feature Importance",
            xaxis_title="Importance Score",
            yaxis_title="Feature",
            height=500,
            yaxis={'categoryorder': 'total ascending'}
        )
        
        return fig
    
    def create_churn_rate_by_engagement_plot(self):
        """
        Create plot showing churn rate by engagement level.
        
        Returns:
            Plotly figure
        """
        df = self.user_df
        
        # Create engagement bins
        df['engagement_bin'] = pd.cut(
            df['engagement_score'],
            bins=[0, 25, 50, 75, 100],
            labels=['Low (0-25)', 'Medium (25-50)', 'High (50-75)', 'Very High (75-100)']
        )
        
        # Calculate churn rate by bin
        churn_by_engagement = df.groupby('engagement_bin', observed=True).agg({
            'churned': 'mean',
            'user_id': 'count'
        }).reset_index()
        churn_by_engagement.columns = ['Engagement Level', 'Churn Rate', 'User Count']
        churn_by_engagement['Churn Rate'] *= 100
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=churn_by_engagement['Engagement Level'],
            y=churn_by_engagement['Churn Rate'],
            name='Churn Rate (%)',
            marker_color='#f44336',
            text=[f"{v:.1f}%" for v in churn_by_engagement['Churn Rate']],
            textposition='outside'
        ))
        
        fig.update_layout(
            title="Churn Rate by Engagement Level",
            xaxis_title="Engagement Level",
            yaxis_title="Churn Rate (%)",
            height=500
        )
        
        return fig
    
    def create_warning_signals_table(self):
        """
        Create formatted table of early warning signals.
        
        Returns:
            DataFrame formatted for display
        """
        signals = self.early_warning_signals
        
        if not signals:
            return pd.DataFrame()
        
        table_df = pd.DataFrame([{
            'Signal': s['signal'],
            'Risk Level': s['risk_level'],
            'Churn Rate': f"{s['churn_rate']:.1f}%",
            'Affected Users': f"{s['affected_users']:,}",
            'Recommended Action': s['action']
        } for s in signals])
        
        return table_df
    
    def perform_churn_analysis(self):
        """
        Perform complete churn analysis.
        
        Returns:
            Dictionary with analysis results
        """
        print("\n" + "="*60)
        print("CHURN ANALYSIS")
        print("="*60)
        
        # Identify drivers
        drivers = self.identify_churn_drivers()
        print("\n✓ Top Churn Drivers:")
        for i, driver in enumerate(drivers.head(5).itertuples(), 1):
            print(f"  {i}. {driver.feature.replace('_', ' ').title()}: {driver.importance:.3f}")
        
        # Identify early warning signals
        signals = self.identify_early_warning_signals()
        print(f"\n✓ Identified {len(signals)} Early Warning Signals")
        
        for i, signal in enumerate(signals, 1):
            print(f"\n  {i}. {signal['signal']} [{signal['risk_level']} RISK]")
            print(f"     Churn Rate: {signal['churn_rate']:.1f}%")
            print(f"     Affected Users: {signal['affected_users']:,}")
            print(f"     Action: {signal['action']}")
        
        print("\n" + "="*60 + "\n")
        
        return {
            'drivers': drivers,
            'early_warning_signals': signals,
            'plots': {
                'churn_drivers': self.create_churn_driver_plot(),
                'churn_by_engagement': self.create_churn_rate_by_engagement_plot()
            },
            'warning_table': self.create_warning_signals_table()
        }


if __name__ == "__main__":
    from data_simulation import load_data
    from feature_engineering import FeatureEngineer
    
    user_df, _ = load_data()
    engineer = FeatureEngineer(user_df)
    enhanced_df = engineer.create_all_features()
    
    analyzer = ChurnAnalyzer(enhanced_df)
    results = analyzer.perform_churn_analysis()
