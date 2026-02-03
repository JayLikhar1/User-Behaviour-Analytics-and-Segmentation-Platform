"""
Business Insights & Recommendations Module

Generates actionable product recommendations based on
user segmentation and churn analysis.
"""

import pandas as pd


class InsightsGenerator:
    """
    Generate business insights and recommendations.
    """
    
    def __init__(self, segment_profiles, churn_analysis):
        """
        Initialize with segmentation and churn analysis results.
        
        Args:
            segment_profiles: Dictionary of segment profiles
            churn_analysis: Dictionary from churn analysis
        """
        self.segment_profiles = segment_profiles
        self.churn_analysis = churn_analysis
        self.recommendations = []
    
    def generate_segment_recommendations(self):
        """
        Generate targeted recommendations for each user segment.
        
        Returns:
            List of segment-specific recommendations
        """
        recommendations = []
        
        for segment_id, profile in self.segment_profiles.items():
            segment_name = profile['segment_name']
            churn_rate = profile['churn_rate']
            engagement = profile['avg_engagement_score']
            consistency = profile['avg_consistency_score']
            
            rec = {
                'segment': segment_name,
                'segment_id': segment_id,
                'size': profile['size'],
                'churn_risk': self._classify_risk(churn_rate),
                'priority': self._calculate_priority(profile),
                'recommendations': [],
                'expected_impact': ''
            }
            
            # Power Users
            if 'Power' in segment_name:
                rec['recommendations'] = [
                    "Implement VIP program with exclusive features",
                    "Beta access to new features for feedback",
                    "Community leadership opportunities",
                    "Advanced analytics and insights dashboards"
                ]
                rec['expected_impact'] = 'Maintain high retention, leverage as advocates'
            
            # Active Collaborators
            elif 'Active' in segment_name or 'Collaborator' in segment_name:
                rec['recommendations'] = [
                    "Encourage power user behaviors through gamification",
                    "Promote advanced collaboration features",
                    "Team success stories and best practices",
                    "Integration with productivity tools"
                ]
                rec['expected_impact'] = 'Upgrade to power users, reduce moderate churn'
            
            # Casual Users
            elif 'Casual' in segment_name:
                rec['recommendations'] = [
                    "Habit-forming nudges and reminders",
                    "Simplified onboarding for key features",
                    "Email digests of team activity",
                    "Mobile push notifications for engagement",
                    "Quick-win features to demonstrate value"
                ]
                rec['expected_impact'] = 'Increase consistency, prevent drift to at-risk'
            
            # At-Risk Users
            elif 'At-Risk' in segment_name or 'Risk' in segment_name:
                rec['recommendations'] = [
                    "URGENT: Personalized re-engagement campaigns",
                    "1-on-1 success coaching or check-ins",
                    "Identify and resolve friction points",
                    "Special offers or trial extensions",
                    "Win-back campaigns for recently inactive"
                ]
                rec['expected_impact'] = 'Reduce churn by 20-30% through intervention'
            
            recommendations.append(rec)
        
        return recommendations
    
    def generate_product_recommendations(self):
        """
        Generate product-level recommendations based on churn drivers.
        
        Returns:
            List of product recommendations
        """
        drivers = self.churn_analysis.get('drivers', pd.DataFrame())
        signals = self.churn_analysis.get('early_warning_signals', [])
        
        product_recs = []
        
        # Based on top churn drivers
        if not drivers.empty:
            top_driver = drivers.iloc[0]
            
            if 'consistency' in top_driver['feature']:
                product_recs.append({
                    'area': 'User Activation & Habits',
                    'issue': 'Low consistency is top churn driver',
                    'recommendations': [
                        "Implement streak tracking and rewards",
                        "Daily digest emails with personalized content",
                        "Mobile app with push notifications",
                        "Habit-forming UI patterns and nudges"
                    ],
                    'kpis': ['Daily Active Users', 'Weekly Active Users', 'Usage Consistency']
                })
            
            if 'engagement' in top_driver['feature']:
                product_recs.append({
                    'area': 'Feature Adoption',
                    'issue': 'Low engagement indicates value realization gap',
                    'recommendations': [
                        "Improved onboarding flow with interactive tutorials",
                        "In-app feature discovery and tooltips",
                        "Success milestones and celebrations",
                        "Contextual help and use case templates"
                    ],
                    'kpis': ['Feature Adoption Rate', 'Time to First Value', 'Active Features per User']
                })
            
            if 'collaboration' in top_driver['feature']:
                product_recs.append({
                    'area': 'Team Collaboration',
                    'issue': 'Limited collaboration depth indicates siloed usage',
                    'recommendations': [
                        "Team-based workflows and templates",
                        "Shared workspaces with real-time collaboration",
                        "@mentions and team notifications",
                        "Team analytics dashboard for managers"
                    ],
                    'kpis': ['Collaboration Depth', 'Team Engagement', 'Multi-user Sessions']
                })
        
        # Based on early warning signals
        for signal in signals:
            if signal['risk_level'] in ['HIGH', 'CRITICAL']:
                product_recs.append({
                    'area': 'Churn Prevention',
                    'issue': signal['signal'],
                    'recommendations': [signal['action']],
                    'kpis': ['Churn Rate', 'At-Risk User Recovery Rate']
                })
        
        return product_recs
    
    def _classify_risk(self, churn_rate):
        """
        Classify churn risk level.
        
        Args:
            churn_rate: Churn rate percentage
        
        Returns:
            Risk classification string
        """
        if churn_rate > 50:
            return 'CRITICAL'
        elif churn_rate > 30:
            return 'HIGH'
        elif churn_rate > 15:
            return 'MEDIUM'
        else:
            return 'LOW'
    
    def _calculate_priority(self, profile):
        """
        Calculate intervention priority score.
        
        Args:
            profile: Segment profile dictionary
        
        Returns:
            Priority score (1-5, higher = more urgent)
        """
        churn_rate = profile['churn_rate']
        size = profile['size']
        
        # High churn rate + large segment = highest priority
        if churn_rate > 50 and size > 500:
            return 5
        elif churn_rate > 50:
            return 4
        elif churn_rate > 30 and size > 500:
            return 4
        elif churn_rate > 30:
            return 3
        elif churn_rate > 15:
            return 2
        else:
            return 1
    
    def generate_executive_summary(self):
        """
        Generate executive summary of key findings.
        
        Returns:
            Dictionary with executive summary
        """
        # Calculate overall metrics
        total_users = sum(p['size'] for p in self.segment_profiles.values())
        weighted_churn = sum(p['churn_rate'] * p['size'] for p in self.segment_profiles.values()) / total_users
        
        # Identify highest risk segment
        highest_risk = max(self.segment_profiles.values(), key=lambda x: x['churn_rate'])
        
        # Identify largest opportunity
        at_risk_users = sum(p['size'] for p in self.segment_profiles.values() if p['churn_rate'] > 30)
        
        summary = {
            'total_users': total_users,
            'overall_churn_rate': weighted_churn,
            'at_risk_users': at_risk_users,
            'highest_risk_segment': highest_risk['segment_name'],
            'highest_risk_churn': highest_risk['churn_rate'],
            'top_churn_driver': self.churn_analysis['drivers'].iloc[0]['feature'] if not self.churn_analysis['drivers'].empty else 'N/A',
            'critical_warnings': len([s for s in self.churn_analysis['early_warning_signals'] if s['risk_level'] in ['HIGH', 'CRITICAL']]),
            'key_insight': self._generate_key_insight()
        }
        
        return summary
    
    def _generate_key_insight(self):
        """
        Generate the single most important insight.
        
        Returns:
            String with key insight
        """
        drivers = self.churn_analysis.get('drivers', pd.DataFrame())
        
        if drivers.empty:
            return "Churn analysis incomplete"
        
        top_driver = drivers.iloc[0]['feature'].replace('_', ' ').title()
        
        return f"{top_driver} is the strongest predictor of churn. Focus product improvements on increasing this metric, especially for at-risk segments."
    
    def generate_all_insights(self):
        """
        Generate complete insights package.
        
        Returns:
            Dictionary with all insights and recommendations
        """
        print("\n" + "="*60)
        print("BUSINESS INSIGHTS & RECOMMENDATIONS")
        print("="*60)
        
        segment_recs = self.generate_segment_recommendations()
        product_recs = self.generate_product_recommendations()
        exec_summary = self.generate_executive_summary()
        
        print("\n✓ Executive Summary:")
        print(f"  Total Users: {exec_summary['total_users']:,}")
        print(f"  Overall Churn Rate: {exec_summary['overall_churn_rate']:.1f}%")
        print(f"  At-Risk Users: {exec_summary['at_risk_users']:,}")
        print(f"  Top Churn Driver: {exec_summary['top_churn_driver']}")
        print(f"\n  Key Insight: {exec_summary['key_insight']}")
        
        print("\n✓ Segment Recommendations:")
        for rec in segment_recs:
            print(f"\n  {rec['segment']} (Priority: {rec['priority']}/5)")
            print(f"  Size: {rec['size']:,} users | Risk: {rec['churn_risk']}")
            print(f"  Expected Impact: {rec['expected_impact']}")
        
        print("\n✓ Product Recommendations:")
        for i, rec in enumerate(product_recs, 1):
            print(f"\n  {i}. {rec['area']}")
            print(f"     Issue: {rec['issue']}")
        
        print("\n" + "="*60 + "\n")
        
        return {
            'executive_summary': exec_summary,
            'segment_recommendations': segment_recs,
            'product_recommendations': product_recs
        }


if __name__ == "__main__":
    from data_simulation import load_data
    from feature_engineering import FeatureEngineer
    from segmentation import UserSegmentation
    from churn_analysis import ChurnAnalyzer
    
    user_df, _ = load_data()
    engineer = FeatureEngineer(user_df)
    enhanced_df = engineer.create_all_features()
    
    segmenter = UserSegmentation(enhanced_df, n_clusters=4)
    seg_results = segmenter.perform_segmentation()
    
    analyzer = ChurnAnalyzer(seg_results['user_df'])
    churn_results = analyzer.perform_churn_analysis()
    
    insights = InsightsGenerator(seg_results['profiles'], churn_results)
    all_insights = insights.generate_all_insights()
