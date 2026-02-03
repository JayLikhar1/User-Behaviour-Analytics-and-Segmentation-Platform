"""
Feature Engineering Module

Creates meaningful behavioral features from raw user activity data.
Features are designed to capture engagement patterns, consistency, and collaboration depth.
"""

import pandas as pd
import numpy as np


class FeatureEngineer:
    """
    Engineer behavioral features for user segmentation and churn analysis.
    """
    
    def __init__(self, user_df):
        """
        Initialize with user activity data.
        
        Args:
            user_df: DataFrame with user activity metrics
        """
        self.user_df = user_df.copy()
        self.feature_descriptions = {}
    
    def create_engagement_score(self):
        """
        Create a composite engagement score.
        
        Combines multiple activity metrics weighted by importance:
        - Session frequency (25%)
        - Message activity (30%)
        - File collaboration (20%)
        - Call participation (25%)
        
        Why this matters:
        Engagement score provides a single metric to assess overall user activity.
        Higher engagement typically correlates with product stickiness and lower churn.
        """
        # Normalize each metric to 0-1 scale
        df = self.user_df
        
        session_norm = (df['total_sessions'] - df['total_sessions'].min()) / \
                      (df['total_sessions'].max() - df['total_sessions'].min() + 1e-6)
        
        message_norm = (df['messages_sent'] - df['messages_sent'].min()) / \
                      (df['messages_sent'].max() - df['messages_sent'].min() + 1e-6)
        
        file_norm = (df['files_uploaded'] - df['files_uploaded'].min()) / \
                   (df['files_uploaded'].max() - df['files_uploaded'].min() + 1e-6)
        
        call_norm = (df['calls_joined'] - df['calls_joined'].min()) / \
                   (df['calls_joined'].max() - df['calls_joined'].min() + 1e-6)
        
        # Weighted combination
        engagement_score = (
            0.25 * session_norm +
            0.30 * message_norm +
            0.20 * file_norm +
            0.25 * call_norm
        ) * 100
        
        self.user_df['engagement_score'] = engagement_score
        
        self.feature_descriptions['engagement_score'] = {
            'name': 'Engagement Score',
            'description': 'Composite metric combining session frequency, messaging, file sharing, and calls',
            'importance': 'Primary indicator of overall user activity and product stickiness',
            'range': '0-100 (higher = more engaged)'
        }
    
    def create_consistency_score(self):
        """
        Create a consistency score based on days active.
        
        Why this matters:
        Consistency is often more important than total volume.
        Users who engage regularly (even if lightly) have better retention
        than users with sporadic high-volume usage.
        """
        df = self.user_df
        consistency_score = (df['days_active_last_30'] / 30) * 100
        
        self.user_df['consistency_score'] = consistency_score
        
        self.feature_descriptions['consistency_score'] = {
            'name': 'Consistency Score',
            'description': 'Percentage of days active in the last 30 days',
            'importance': 'Regular engagement is a stronger retention signal than sporadic high activity',
            'range': '0-100 (higher = more consistent)'
        }
    
    def create_communication_intensity(self):
        """
        Messages per active day.
        
        Why this matters:
        High communication intensity indicates the platform is central
        to the user's workflow and team collaboration.
        """
        df = self.user_df
        comm_intensity = df['messages_sent'] / (df['days_active_last_30'] + 1)
        
        self.user_df['communication_intensity'] = comm_intensity
        
        self.feature_descriptions['communication_intensity'] = {
            'name': 'Communication Intensity',
            'description': 'Average messages sent per active day',
            'importance': 'Indicates how central the platform is to daily workflow',
            'range': 'Varies (higher = more communication-dependent)'
        }
    
    def create_collaboration_depth(self):
        """
        Combines file uploads and calls to measure collaboration.
        
        Why this matters:
        Users who both share files AND participate in calls are more
        deeply integrated into team workflows, indicating higher value
        derived from the platform.
        """
        df = self.user_df
        collab_depth = np.sqrt(df['files_uploaded'] * df['calls_joined'])
        
        self.user_df['collaboration_depth'] = collab_depth
        
        self.feature_descriptions['collaboration_depth'] = {
            'name': 'Collaboration Depth',
            'description': 'Geometric mean of file sharing and call participation',
            'importance': 'Multi-channel collaboration indicates deeper team integration',
            'range': 'Varies (higher = more collaborative)'
        }
    
    def create_session_quality(self):
        """
        Average session duration as a quality metric.
        
        Why this matters:
        Longer sessions suggest users are accomplishing meaningful work,
        not just checking in briefly.
        """
        df = self.user_df
        self.user_df['session_quality'] = df['avg_session_duration']
        
        self.feature_descriptions['session_quality'] = {
            'name': 'Session Quality',
            'description': 'Average duration of user sessions (minutes)',
            'importance': 'Longer sessions indicate meaningful work vs. quick check-ins',
            'range': 'Minutes (higher = deeper engagement per session)'
        }
    
    def create_activity_diversity(self):
        """
        Number of different activity types user engages in.
        
        Why this matters:
        Users who utilize multiple features (messages, files, calls)
        have discovered more value in the platform and are less likely to churn.
        """
        df = self.user_df
        
        activity_diversity = (
            (df['messages_sent'] > 0).astype(int) +
            (df['files_uploaded'] > 0).astype(int) +
            (df['calls_joined'] > 0).astype(int)
        )
        
        self.user_df['activity_diversity'] = activity_diversity
        
        self.feature_descriptions['activity_diversity'] = {
            'name': 'Activity Diversity',
            'description': 'Number of different activity types (messages, files, calls)',
            'importance': 'Feature discovery correlates with perceived value and retention',
            'range': '0-3 (higher = more features utilized)'
        }
    
    def create_all_features(self):
        """
        Create all engineered features.
        
        Returns:
            DataFrame with all original and engineered features
        """
        print("\n" + "="*60)
        print("FEATURE ENGINEERING")
        print("="*60)
        
        self.create_engagement_score()
        self.create_consistency_score()
        self.create_communication_intensity()
        self.create_collaboration_depth()
        self.create_session_quality()
        self.create_activity_diversity()
        
        print(f"✓ Created {len(self.feature_descriptions)} engineered features")
        print("\nFeature Descriptions:")
        for i, (feature, desc) in enumerate(self.feature_descriptions.items(), 1):
            print(f"\n{i}. {desc['name']}")
            print(f"   Description: {desc['description']}")
            print(f"   Importance: {desc['importance']}")
        
        print("\n" + "="*60 + "\n")
        
        return self.user_df
    
    def get_feature_descriptions(self):
        """
        Get descriptions of all engineered features.
        
        Returns:
            Dictionary of feature descriptions
        """
        return self.feature_descriptions


if __name__ == "__main__":
    # Test with sample data
    from data_simulation import load_data
    
    user_df, _ = load_data()
    engineer = FeatureEngineer(user_df)
    enhanced_df = engineer.create_all_features()
    
    print("\nSample Enhanced Data:")
    print(enhanced_df[['user_id', 'engagement_score', 'consistency_score', 'churned']].head(10))
