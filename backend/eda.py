"""
Exploratory Data Analysis Module

Performs comprehensive EDA to understand user behavior patterns,
identify differences between churned and retained users, and
generate actionable insights.
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots


class ExploratoryAnalyzer:
    """
    Perform exploratory data analysis on user behavior data.
    """
    
    def __init__(self, user_df):
        """
        Initialize with user data.
        
        Args:
            user_df: DataFrame with user activity metrics
        """
        self.user_df = user_df.copy()
        self.insights = []
    
    def generate_summary_statistics(self):
        """
        Generate high-level summary statistics.
        
        Returns:
            Dictionary of summary metrics
        """
        df = self.user_df
        
        summary = {
            'total_users': len(df),
            'churned_users': df['churned'].sum(),
            'retained_users': (df['churned'] == 0).sum(),
            'churn_rate': df['churned'].mean() * 100,
            'avg_sessions': df['total_sessions'].mean(),
            'avg_messages': df['messages_sent'].mean(),
            'avg_active_days': df['days_active_last_30'].mean()
        }
        
        return summary
    
    def compare_churned_vs_retained(self):
        """
        Compare key metrics between churned and retained users.
        
        Returns:
            DataFrame with comparative statistics
        """
        df = self.user_df
        
        metrics = ['total_sessions', 'avg_session_duration', 'messages_sent',
                  'files_uploaded', 'calls_joined', 'days_active_last_30']
        
        retained = df[df['churned'] == 0][metrics]
        churned = df[df['churned'] == 1][metrics]
        
        comparison = pd.DataFrame({
            'Metric': metrics,
            'Retained (Avg)': [retained[m].mean() for m in metrics],
            'Churned (Avg)': [churned[m].mean() for m in metrics],
            'Difference (%)': [
                ((retained[m].mean() - churned[m].mean()) / (churned[m].mean() + 1e-6)) * 100
                for m in metrics
            ]
        })
        
        return comparison
    
    def identify_engagement_patterns(self):
        """
        Identify key engagement patterns and differences.
        
        Returns:
            List of insights
        """
        insights = []
        
        comparison = self.compare_churned_vs_retained()
        
        # Top differentiators
        top_diff = comparison.nlargest(3, 'Difference (%)')
        
        insights.append({
            'title': 'Top Behavioral Differences',
            'description': 'Churned vs Retained Users',
            'details': top_diff.to_dict('records')
        })
        
        # Activity level analysis
        df = self.user_df
        low_activity_churn = df[df['total_sessions'] < df['total_sessions'].quantile(0.25)]['churned'].mean()
        high_activity_churn = df[df['total_sessions'] > df['total_sessions'].quantile(0.75)]['churned'].mean()
        
        insights.append({
            'title': 'Activity Level Impact',
            'description': f'Low activity users have {low_activity_churn:.1%} churn rate vs {high_activity_churn:.1%} for high activity users',
            'details': {
                'low_activity_churn': low_activity_churn * 100,
                'high_activity_churn': high_activity_churn * 100,
                'risk_multiplier': low_activity_churn / (high_activity_churn + 1e-6)
            }
        })
        
        # Consistency analysis
        low_consistency_churn = df[df['days_active_last_30'] < 10]['churned'].mean()
        high_consistency_churn = df[df['days_active_last_30'] >= 20]['churned'].mean()
        
        insights.append({
            'title': 'Consistency Impact',
            'description': f'Users active <10 days: {low_consistency_churn:.1%} churn vs users active ≥20 days: {high_consistency_churn:.1%} churn',
            'details': {
                'low_consistency_churn': low_consistency_churn * 100,
                'high_consistency_churn': high_consistency_churn * 100
            }
        })
        
        self.insights = insights
        return insights
    
    def create_churn_distribution_plot(self):
        """
        Create distribution plots for key metrics by churn status.
        
        Returns:
            Plotly figure
        """
        df = self.user_df
        
        fig = make_subplots(
            rows=2, cols=3,
            subplot_titles=('Sessions', 'Session Duration', 'Messages',
                          'Files Uploaded', 'Calls Joined', 'Days Active')
        )
        
        metrics = [
            ('total_sessions', 1, 1),
            ('avg_session_duration', 1, 2),
            ('messages_sent', 1, 3),
            ('files_uploaded', 2, 1),
            ('calls_joined', 2, 2),
            ('days_active_last_30', 2, 3)
        ]
        
        for metric, row, col in metrics:
            # Retained users
            fig.add_trace(
                go.Histogram(
                    x=df[df['churned'] == 0][metric],
                    name='Retained',
                    marker_color='#4CAF50',
                    opacity=0.7,
                    legendgroup='retained',
                    showlegend=(row == 1 and col == 1)
                ),
                row=row, col=col
            )
            
            # Churned users
            fig.add_trace(
                go.Histogram(
                    x=df[df['churned'] == 1][metric],
                    name='Churned',
                    marker_color='#f44336',
                    opacity=0.7,
                    legendgroup='churned',
                    showlegend=(row == 1 and col == 1)
                ),
                row=row, col=col
            )
        
        fig.update_layout(
            height=600,
            title_text="Distribution of User Metrics by Churn Status",
            showlegend=True,
            barmode='overlay'
        )
        
        return fig
    
    def create_correlation_heatmap(self):
        """
        Create correlation heatmap of activity metrics.
        
        Returns:
            Plotly figure
        """
        df = self.user_df
        
        metrics = ['total_sessions', 'avg_session_duration', 'messages_sent',
                  'files_uploaded', 'calls_joined', 'days_active_last_30', 'churned']
        
        corr_matrix = df[metrics].corr()
        
        fig = go.Figure(data=go.Heatmap(
            z=corr_matrix.values,
            x=[m.replace('_', ' ').title() for m in metrics],
            y=[m.replace('_', ' ').title() for m in metrics],
            colorscale='RdBu',
            zmid=0,
            text=np.round(corr_matrix.values, 2),
            texttemplate='%{text}',
            textfont={"size": 10},
            colorbar=dict(title="Correlation")
        ))
        
        fig.update_layout(
            title="Correlation Matrix: Activity Metrics vs Churn",
            height=500,
            xaxis_title="",
            yaxis_title=""
        )
        
        return fig
    
    def create_engagement_scatter(self):
        """
        Create scatter plot of engagement vs consistency.
        
        Returns:
            Plotly figure
        """
        df = self.user_df
        
        # Calculate simple engagement metric for visualization
        df['simple_engagement'] = df['total_sessions'] * df['avg_session_duration']
        
        fig = px.scatter(
            df,
            x='days_active_last_30',
            y='simple_engagement',
            color='churned',
            color_discrete_map={0: '#4CAF50', 1: '#f44336'},
            labels={
                'days_active_last_30': 'Days Active (Last 30 Days)',
                'simple_engagement': 'Engagement Level (Sessions × Duration)',
                'churned': 'Status'
            },
            title='User Engagement vs Consistency',
            opacity=0.6
        )
        
        fig.update_layout(
            height=500,
            legend=dict(
                title='User Status',
                orientation='h',
                yanchor='bottom',
                y=1.02,
                xanchor='right',
                x=1
            )
        )
        
        # Update legend labels
        fig.for_each_trace(lambda t: t.update(name='Retained' if t.name == '0' else 'Churned'))
        
        return fig
    
    def perform_full_eda(self):
        """
        Perform complete exploratory analysis.
        
        Returns:
            Dictionary with all EDA results
        """
        print("\n" + "="*60)
        print("EXPLORATORY DATA ANALYSIS")
        print("="*60)
        
        summary = self.generate_summary_statistics()
        comparison = self.compare_churned_vs_retained()
        insights = self.identify_engagement_patterns()
        
        print(f"\n✓ Total Users: {summary['total_users']:,}")
        print(f"✓ Churn Rate: {summary['churn_rate']:.1f}%")
        print(f"✓ Churned Users: {summary['churned_users']:,}")
        print(f"✓ Retained Users: {summary['retained_users']:,}")
        
        print("\n" + "="*60)
        print("KEY INSIGHTS")
        print("="*60)
        
        for i, insight in enumerate(insights, 1):
            print(f"\n{i}. {insight['title']}")
            print(f"   {insight['description']}")
        
        print("\n" + "="*60 + "\n")
        
        return {
            'summary': summary,
            'comparison': comparison,
            'insights': insights,
            'plots': {
                'distribution': self.create_churn_distribution_plot(),
                'correlation': self.create_correlation_heatmap(),
                'scatter': self.create_engagement_scatter()
            }
        }


if __name__ == "__main__":
    from data_simulation import load_data
    
    user_df, _ = load_data()
    analyzer = ExploratoryAnalyzer(user_df)
    results = analyzer.perform_full_eda()
