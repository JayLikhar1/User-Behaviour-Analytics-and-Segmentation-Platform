"""
User Activity Data Simulation Module

Simulates realistic user behavior data for a digital collaboration platform
similar to Microsoft Teams/Office 365.

Generates both user-level aggregated data and event-level activity logs.
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import os

np.random.seed(42)


class UserDataSimulator:
    """
    Simulates realistic user behavior data for a collaboration platform.
    
    Creates natural variance in user engagement patterns with clear behavioral
    differences between churned and retained users.
    """
    
    def __init__(self, n_users=5000, days_window=30):
        """
        Initialize the simulator.
        
        Args:
            n_users: Number of users to simulate
            days_window: Time window for analysis (default 30 days)
        """
        self.n_users = n_users
        self.days_window = days_window
        self.data_dir = os.path.join(os.path.dirname(__file__), 'data')
        
        # Create data directory if it doesn't exist
        os.makedirs(self.data_dir, exist_ok=True)
    
    def generate_user_segments(self):
        """
        Generate different user segments with distinct behavior patterns.
        
        Segments:
        - Power Users (15%): High engagement, low churn
        - Active Users (35%): Regular engagement, moderate churn
        - Casual Users (30%): Low engagement, higher churn
        - At-Risk Users (20%): Declining engagement, high churn
        """
        segment_sizes = [
            int(self.n_users * 0.15),  # Power users
            int(self.n_users * 0.35),  # Active users
            int(self.n_users * 0.30),  # Casual users
        ]
        segment_sizes.append(self.n_users - sum(segment_sizes))  # At-risk users
        
        segments = []
        for i, size in enumerate(segment_sizes):
            segments.extend([i] * size)
        
        np.random.shuffle(segments)
        return segments
    
    def simulate_user_data(self):
        """
        Generate user-level aggregated activity data.
        
        Returns:
            DataFrame with user activity metrics
        """
        segments = self.generate_user_segments()
        
        # Initialize data structures
        user_ids = [f"user_{i:05d}" for i in range(self.n_users)]
        data = []
        
        for i, (user_id, segment) in enumerate(zip(user_ids, segments)):
            # Base engagement levels by segment
            if segment == 0:  # Power users
                base_sessions = np.random.randint(20, 50)
                base_duration = np.random.uniform(45, 120)
                base_messages = np.random.randint(80, 300)
                base_files = np.random.randint(10, 50)
                base_calls = np.random.randint(15, 40)
                base_active_days = np.random.randint(25, 31)
                churn_prob = 0.05
            elif segment == 1:  # Active users
                base_sessions = np.random.randint(10, 25)
                base_duration = np.random.uniform(25, 60)
                base_messages = np.random.randint(30, 100)
                base_files = np.random.randint(5, 20)
                base_calls = np.random.randint(5, 20)
                base_active_days = np.random.randint(15, 25)
                churn_prob = 0.15
            elif segment == 2:  # Casual users
                base_sessions = np.random.randint(3, 12)
                base_duration = np.random.uniform(10, 30)
                base_messages = np.random.randint(5, 40)
                base_files = np.random.randint(1, 10)
                base_calls = np.random.randint(1, 8)
                base_active_days = np.random.randint(5, 15)
                churn_prob = 0.35
            else:  # At-risk users
                base_sessions = np.random.randint(1, 8)
                base_duration = np.random.uniform(5, 20)
                base_messages = np.random.randint(0, 20)
                base_files = np.random.randint(0, 5)
                base_calls = np.random.randint(0, 5)
                base_active_days = np.random.randint(1, 10)
                churn_prob = 0.70
            
            # Determine if user churned
            churned = 1 if np.random.random() < churn_prob else 0
            
            # If churned, reduce metrics
            if churned:
                reduction_factor = np.random.uniform(0.3, 0.7)
                base_sessions = int(base_sessions * reduction_factor)
                base_duration *= reduction_factor
                base_messages = int(base_messages * reduction_factor)
                base_files = int(base_files * reduction_factor)
                base_calls = int(base_calls * reduction_factor)
                base_active_days = int(base_active_days * reduction_factor)
            
            # Add some random noise
            noise_factor = np.random.uniform(0.9, 1.1)
            
            user_data = {
                'user_id': user_id,
                'segment': segment,
                'total_sessions': max(0, int(base_sessions * noise_factor)),
                'avg_session_duration': max(0, base_duration * noise_factor),
                'messages_sent': max(0, int(base_messages * noise_factor)),
                'files_uploaded': max(0, int(base_files * noise_factor)),
                'calls_joined': max(0, int(base_calls * noise_factor)),
                'days_active_last_30': max(0, min(30, int(base_active_days * noise_factor))),
                'churned': churned
            }
            
            data.append(user_data)
        
        df = pd.DataFrame(data)
        
        # Save to CSV
        output_path = os.path.join(self.data_dir, 'user_activity_data.csv')
        df.to_csv(output_path, index=False)
        print(f"✓ User data generated: {len(df)} users")
        print(f"  Saved to: {output_path}")
        print(f"  Churn rate: {df['churned'].mean():.1%}")
        
        return df
    
    def generate_event_logs(self, user_df):
        """
        Generate detailed event-level activity logs.
        
        Args:
            user_df: User-level DataFrame from simulate_user_data()
        
        Returns:
            DataFrame with event-level logs
        """
        events = []
        event_types = ['login', 'message', 'file_upload', 'call_join', 'call_end']
        
        base_date = datetime.now() - timedelta(days=self.days_window)
        
        for _, user in user_df.iterrows():
            n_events = user['total_sessions'] * np.random.randint(3, 10)
            
            for _ in range(n_events):
                event_type = np.random.choice(event_types, p=[0.15, 0.40, 0.20, 0.10, 0.15])
                event_timestamp = base_date + timedelta(
                    days=np.random.randint(0, self.days_window),
                    hours=np.random.randint(0, 24),
                    minutes=np.random.randint(0, 60)
                )
                
                event = {
                    'user_id': user['user_id'],
                    'event_type': event_type,
                    'timestamp': event_timestamp,
                    'session_duration': np.random.uniform(5, user['avg_session_duration']) if event_type == 'login' else None
                }
                events.append(event)
        
        event_df = pd.DataFrame(events)
        event_df = event_df.sort_values('timestamp').reset_index(drop=True)
        
        # Save to CSV
        output_path = os.path.join(self.data_dir, 'event_logs.csv')
        event_df.to_csv(output_path, index=False)
        print(f"✓ Event logs generated: {len(event_df):,} events")
        print(f"  Saved to: {output_path}")
        
        return event_df
    
    def generate_all_data(self):
        """
        Generate complete dataset (user data + event logs).
        
        Returns:
            Tuple of (user_df, event_df)
        """
        print("\n" + "="*60)
        print("GENERATING USER BEHAVIOR DATA")
        print("="*60)
        
        user_df = self.simulate_user_data()
        event_df = self.generate_event_logs(user_df)
        
        print("\n" + "="*60)
        print("DATA GENERATION COMPLETE")
        print("="*60 + "\n")
        
        return user_df, event_df


def load_data():
    """
    Load previously generated data.
    
    Returns:
        Tuple of (user_df, event_df) or None if data doesn't exist
    """
    data_dir = os.path.join(os.path.dirname(__file__), 'data')
    user_path = os.path.join(data_dir, 'user_activity_data.csv')
    event_path = os.path.join(data_dir, 'event_logs.csv')
    
    if os.path.exists(user_path) and os.path.exists(event_path):
        user_df = pd.read_csv(user_path)
        event_df = pd.read_csv(event_path)
        return user_df, event_df
    return None


if __name__ == "__main__":
    # Generate data when run directly
    simulator = UserDataSimulator(n_users=5000, days_window=30)
    user_df, event_df = simulator.generate_all_data()
    
    print("\nSample User Data:")
    print(user_df.head())
    print("\nSample Event Logs:")
    print(event_df.head())
