"""
Test Script for User Behavior Analytics Platform

Validates all components of the analytics platform.
"""

import sys
from data_simulation import load_data
from feature_engineering import FeatureEngineer
from eda import ExploratoryAnalyzer
from segmentation import UserSegmentation
from churn_analysis import ChurnAnalyzer
from insights import InsightsGenerator


def test_data_loading():
    """Test data loading."""
    print("Testing Data Loading...")
    user_df, event_df = load_data()
    
    assert len(user_df) > 0, "User data is empty"
    assert len(event_df) > 0, "Event data is empty"
    assert 'user_id' in user_df.columns, "Missing user_id column"
    assert 'churned' in user_df.columns, "Missing churned column"
    
    print(f"✓ Loaded {len(user_df)} users and {len(event_df)} events")
    return user_df, event_df


def test_feature_engineering(user_df):
    """Test feature engineering."""
    print("\nTesting Feature Engineering...")
    engineer = FeatureEngineer(user_df)
    enhanced_df = engineer.create_all_features()
    
    expected_features = [
        'engagement_score', 'consistency_score', 'communication_intensity',
        'collaboration_depth', 'session_quality', 'activity_diversity'
    ]
    
    for feature in expected_features:
        assert feature in enhanced_df.columns, f"Missing feature: {feature}"
    
    print(f"✓ Created {len(expected_features)} engineered features")
    return enhanced_df


def test_eda(enhanced_df):
    """Test exploratory data analysis."""
    print("\nTesting Exploratory Data Analysis...")
    analyzer = ExploratoryAnalyzer(enhanced_df)
    results = analyzer.perform_full_eda()
    
    assert 'summary' in results, "Missing summary in EDA results"
    assert 'comparison' in results, "Missing comparison in EDA results"
    assert 'insights' in results, "Missing insights in EDA results"
    
    print(f"✓ Generated {len(results['insights'])} key insights")
    return results


def test_segmentation(enhanced_df):
    """Test user segmentation."""
    print("\nTesting User Segmentation...")
    segmenter = UserSegmentation(enhanced_df, n_clusters=4)
    results = segmenter.perform_segmentation()
    
    assert 'user_df' in results, "Missing user_df in segmentation results"
    assert 'profiles' in results, "Missing profiles in segmentation results"
    assert len(results['profiles']) == 4, "Expected 4 segments"
    
    print(f"✓ Created {len(results['profiles'])} user segments")
    return results


def test_churn_analysis(seg_results):
    """Test churn analysis."""
    print("\nTesting Churn Analysis...")
    analyzer = ChurnAnalyzer(seg_results['user_df'])
    results = analyzer.perform_churn_analysis()
    
    assert 'drivers' in results, "Missing drivers in churn results"
    assert 'early_warning_signals' in results, "Missing warning signals"
    assert len(results['drivers']) > 0, "No churn drivers identified"
    
    print(f"✓ Identified {len(results['early_warning_signals'])} early warning signals")
    return results


def test_insights(seg_results, churn_results):
    """Test insights generation."""
    print("\nTesting Insights Generation...")
    insights_gen = InsightsGenerator(seg_results['profiles'], churn_results)
    results = insights_gen.generate_all_insights()
    
    assert 'executive_summary' in results, "Missing executive summary"
    assert 'segment_recommendations' in results, "Missing segment recommendations"
    assert 'product_recommendations' in results, "Missing product recommendations"
    
    print(f"✓ Generated {len(results['segment_recommendations'])} segment recommendations")
    print(f"✓ Generated {len(results['product_recommendations'])} product recommendations")
    return results


def main():
    """Run all tests."""
    print("="*60)
    print("USER BEHAVIOR ANALYTICS PLATFORM - TEST SUITE")
    print("="*60)
    
    try:
        # Test each component
        user_df, event_df = test_data_loading()
        enhanced_df = test_feature_engineering(user_df)
        eda_results = test_eda(enhanced_df)
        seg_results = test_segmentation(enhanced_df)
        churn_results = test_churn_analysis(seg_results)
        insights = test_insights(seg_results, churn_results)
        
        print("\n" + "="*60)
        print("✅ ALL TESTS PASSED")
        print("="*60)
        
        # Print summary
        exec_summary = insights['executive_summary']
        print(f"\nPlatform Summary:")
        print(f"  Total Users: {exec_summary['total_users']:,}")
        print(f"  Overall Churn Rate: {exec_summary['overall_churn_rate']:.1f}%")
        print(f"  At-Risk Users: {exec_summary['at_risk_users']:,}")
        print(f"  Top Churn Driver: {exec_summary['top_churn_driver']}")
        
        return 0
        
    except Exception as e:
        print(f"\n❌ TEST FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
