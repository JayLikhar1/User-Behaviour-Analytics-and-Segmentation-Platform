"""
User Segmentation Module

Performs behavioral segmentation using clustering algorithms
to identify distinct user groups with similar engagement patterns.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots


class UserSegmentation:
    """
    Segment users based on behavioral patterns using clustering.
    """
    
    def __init__(self, user_df, n_clusters=4):
        """
        Initialize segmentation model.
        
        Args:
            user_df: DataFrame with user features
            n_clusters: Number of segments to create
        """
        self.user_df = user_df.copy()
        self.n_clusters = n_clusters
        self.scaler = StandardScaler()
        self.model = None
        self.segment_profiles = {}
    
    def prepare_features(self):
        """
        Prepare features for clustering.
        
        Returns:
            Scaled feature matrix
        """
        # Select features for clustering
        feature_cols = [
            'engagement_score',
            'consistency_score',
            'communication_intensity',
            'collaboration_depth',
            'session_quality',
            'activity_diversity'
        ]
        
        # Handle any missing values
        X = self.user_df[feature_cols].fillna(0)
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        
        return X_scaled, feature_cols
    
    def find_optimal_clusters(self, max_clusters=8):
        """
        Find optimal number of clusters using elbow method and silhouette score.
        
        Args:
            max_clusters: Maximum number of clusters to test
        
        Returns:
            Dictionary with metrics for each k
        """
        X_scaled, _ = self.prepare_features()
        
        metrics = {
            'k': [],
            'inertia': [],
            'silhouette': []
        }
        
        for k in range(2, max_clusters + 1):
            kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
            labels = kmeans.fit_predict(X_scaled)
            
            metrics['k'].append(k)
            metrics['inertia'].append(kmeans.inertia_)
            metrics['silhouette'].append(silhouette_score(X_scaled, labels))
        
        return metrics
    
    def perform_clustering(self):
        """
        Perform KMeans clustering on user data.
        
        Returns:
            DataFrame with cluster assignments
        """
        X_scaled, feature_cols = self.prepare_features()
        
        # Fit KMeans
        self.model = KMeans(n_clusters=self.n_clusters, random_state=42, n_init=20)
        self.user_df['cluster'] = self.model.fit_predict(X_scaled)
        
        # Calculate silhouette score
        silhouette = silhouette_score(X_scaled, self.user_df['cluster'])
        
        print(f"✓ Clustering complete with {self.n_clusters} segments")
        print(f"  Silhouette Score: {silhouette:.3f}")
        
        return self.user_df
    
    def create_segment_profiles(self):
        """
        Create detailed profiles for each segment.
        
        Returns:
            Dictionary of segment profiles
        """
        df = self.user_df
        
        segment_names = [
            "Power Users",
            "Active Collaborators",
            "Casual Users",
            "At-Risk Users"
        ]
        
        # Calculate metrics for each cluster
        for cluster_id in range(self.n_clusters):
            cluster_data = df[df['cluster'] == cluster_id]
            
            # Assign name based on engagement characteristics
            avg_engagement = cluster_data['engagement_score'].mean()
            avg_consistency = cluster_data['consistency_score'].mean()
            churn_rate = cluster_data['churned'].mean()
            
            # Determine segment name based on characteristics
            if avg_engagement > 60 and avg_consistency > 60:
                segment_name = "Power Users"
            elif avg_engagement > 40 and churn_rate < 0.25:
                segment_name = "Active Collaborators"
            elif churn_rate < 0.40:
                segment_name = "Casual Users"
            else:
                segment_name = "At-Risk Users"
            
            profile = {
                'segment_id': cluster_id,
                'segment_name': segment_name,
                'size': len(cluster_data),
                'percentage': (len(cluster_data) / len(df)) * 100,
                'churn_rate': churn_rate * 100,
                'avg_engagement_score': avg_engagement,
                'avg_consistency_score': avg_consistency,
                'avg_sessions': cluster_data['total_sessions'].mean(),
                'avg_messages': cluster_data['messages_sent'].mean(),
                'avg_calls': cluster_data['calls_joined'].mean(),
                'avg_active_days': cluster_data['days_active_last_30'].mean(),
                'characteristics': self._describe_segment(cluster_data)
            }
            
            self.segment_profiles[cluster_id] = profile
        
        return self.segment_profiles
    
    def _describe_segment(self, segment_data):
        """
        Generate text description of segment characteristics.
        
        Args:
            segment_data: DataFrame for a specific segment
        
        Returns:
            List of characteristic descriptions
        """
        characteristics = []
        
        # Engagement level
        avg_eng = segment_data['engagement_score'].mean()
        if avg_eng > 60:
            characteristics.append("High engagement across all activities")
        elif avg_eng > 30:
            characteristics.append("Moderate engagement with the platform")
        else:
            characteristics.append("Low overall engagement")
        
        # Consistency
        avg_cons = segment_data['consistency_score'].mean()
        if avg_cons > 60:
            characteristics.append("Very consistent usage pattern")
        elif avg_cons > 30:
            characteristics.append("Irregular usage pattern")
        else:
            characteristics.append("Highly sporadic usage")
        
        # Communication
        avg_comm = segment_data['communication_intensity'].mean()
        if avg_comm > 10:
            characteristics.append("Heavy communicators")
        elif avg_comm > 3:
            characteristics.append("Moderate communication")
        else:
            characteristics.append("Light communication")
        
        # Collaboration
        avg_collab = segment_data['collaboration_depth'].mean()
        if avg_collab > 5:
            characteristics.append("Strong multi-channel collaboration")
        elif avg_collab > 1:
            characteristics.append("Some collaborative activities")
        else:
            characteristics.append("Minimal collaboration")
        
        return characteristics
    
    def create_segment_visualization(self):
        """
        Create visualization of user segments.
        
        Returns:
            Plotly figure
        """
        df = self.user_df
        
        # Create segment names for visualization
        df['segment_name'] = df['cluster'].map(
            {i: self.segment_profiles[i]['segment_name'] for i in range(self.n_clusters)}
        )
        
        fig = px.scatter(
            df,
            x='engagement_score',
            y='consistency_score',
            color='segment_name',
            size='total_sessions',
            hover_data=['messages_sent', 'calls_joined', 'churned'],
            title='User Segments: Engagement vs Consistency',
            labels={
                'engagement_score': 'Engagement Score',
                'consistency_score': 'Consistency Score',
                'segment_name': 'Segment'
            },
            opacity=0.7
        )
        
        fig.update_layout(
            height=600,
            legend=dict(
                title='User Segment',
                orientation='v',
                yanchor='top',
                y=1,
                xanchor='left',
                x=1.02
            )
        )
        
        return fig
    
    def create_segment_comparison_chart(self):
        """
        Create bar chart comparing segments on key metrics.
        
        Returns:
            Plotly figure
        """
        profiles = list(self.segment_profiles.values())
        
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Segment Size', 'Churn Rate (%)',
                          'Avg Engagement Score', 'Avg Active Days')
        )
        
        segment_names = [p['segment_name'] for p in profiles]
        colors = ['#4CAF50', '#2196F3', '#FFC107', '#f44336']
        
        # Segment size
        fig.add_trace(
            go.Bar(
                x=segment_names,
                y=[p['size'] for p in profiles],
                marker_color=colors,
                showlegend=False
            ),
            row=1, col=1
        )
        
        # Churn rate
        fig.add_trace(
            go.Bar(
                x=segment_names,
                y=[p['churn_rate'] for p in profiles],
                marker_color=colors,
                showlegend=False
            ),
            row=1, col=2
        )
        
        # Engagement score
        fig.add_trace(
            go.Bar(
                x=segment_names,
                y=[p['avg_engagement_score'] for p in profiles],
                marker_color=colors,
                showlegend=False
            ),
            row=2, col=1
        )
        
        # Active days
        fig.add_trace(
            go.Bar(
                x=segment_names,
                y=[p['avg_active_days'] for p in profiles],
                marker_color=colors,
                showlegend=False
            ),
            row=2, col=2
        )
        
        fig.update_layout(
            height=600,
            title_text="Segment Comparison: Key Metrics",
            showlegend=False
        )
        
        return fig
    
    def perform_segmentation(self):
        """
        Perform complete segmentation analysis.
        
        Returns:
            Dictionary with segmentation results
        """
        print("\n" + "="*60)
        print("USER SEGMENTATION")
        print("="*60)
        
        # Perform clustering
        self.perform_clustering()
        
        # Create profiles
        profiles = self.create_segment_profiles()
        
        print("\nSegment Profiles:")
        for cluster_id, profile in profiles.items():
            print(f"\n{profile['segment_name']} (Cluster {cluster_id})")
            print(f"  Size: {profile['size']} users ({profile['percentage']:.1f}%)")
            print(f"  Churn Rate: {profile['churn_rate']:.1f}%")
            print(f"  Avg Engagement: {profile['avg_engagement_score']:.1f}")
            print(f"  Characteristics:")
            for char in profile['characteristics']:
                print(f"    • {char}")
        
        print("\n" + "="*60 + "\n")
        
        return {
            'user_df': self.user_df,
            'profiles': profiles,
            'plots': {
                'segment_scatter': self.create_segment_visualization(),
                'segment_comparison': self.create_segment_comparison_chart()
            }
        }


if __name__ == "__main__":
    from data_simulation import load_data
    from feature_engineering import FeatureEngineer
    
    user_df, _ = load_data()
    engineer = FeatureEngineer(user_df)
    enhanced_df = engineer.create_all_features()
    
    segmenter = UserSegmentation(enhanced_df, n_clusters=4)
    results = segmenter.perform_segmentation()
