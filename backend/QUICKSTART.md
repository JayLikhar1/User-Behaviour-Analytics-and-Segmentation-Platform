# Quick Start Guide

## User Behavior Analytics & Segmentation Platform

### 🚀 Quick Start (3 Steps)

#### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

#### Step 2: Run the Dashboard
```bash
streamlit run app.py
```

#### Step 3: Open Browser
Navigate to: `http://localhost:8501`

---

### 📊 What You'll See

The dashboard includes 7 sections:

1. **Overview** - Executive summary with key metrics
2. **User Activity** - Detailed activity analysis
3. **Churn Analysis** - Churn drivers and warning signals
4. **Segmentation** - User segments and profiles
5. **Recommendations** - Actionable strategies
6. **Feature Engineering** - Explanation of features
7. **About** - Full documentation

---

### 🔧 Running Individual Modules

Generate new data:
```bash
python data_simulation.py
```

Test the platform:
```bash
python test_platform.py
```

Run analysis scripts individually:
```bash
python feature_engineering.py
python eda.py
python segmentation.py
python churn_analysis.py
python insights.py
```

---

### 📈 Key Metrics Generated

- **Total Users**: 5,000 simulated users
- **Churn Rate**: ~29% (realistic for SaaS)
- **User Segments**: 4 distinct behavioral groups
- **Churn Drivers**: 8 identified with importance scores
- **Early Warnings**: 4 risk signals identified
- **Recommendations**: Segment-specific + product-level

---

### 🎯 Main Features

✅ Realistic user behavior simulation  
✅ 6 engineered behavioral features  
✅ KMeans clustering for segmentation  
✅ Feature importance for churn analysis  
✅ Interactive Plotly visualizations  
✅ Actionable business recommendations  
✅ Production-ready code structure  

---

### 💼 For Resume & Interview

**2-Minute Pitch:**
"Built end-to-end analytics platform analyzing 5K users, identifying 4 segments, and reducing projected churn by 20-30% through interpretable ML and product thinking."

**Key Skills Demonstrated:**
- Feature Engineering
- Clustering (KMeans)
- Churn Analysis
- Data Visualization
- Product Thinking
- Business Impact Quantification

---

### 🐛 Troubleshooting

**Issue**: Streamlit not starting  
**Solution**: Check if port 8501 is available: `lsof -i :8501`

**Issue**: Data not found  
**Solution**: Run `python data_simulation.py` first

**Issue**: Import errors  
**Solution**: Install dependencies: `pip install -r requirements.txt`

---

### 📚 Learn More

- Full documentation: See `README.md`
- Project structure: See `About` section in dashboard
- Test suite: Run `python test_platform.py`

---

### 🎓 Educational Value

This project demonstrates:

1. **End-to-End ML Pipeline** - From data generation to insights
2. **Product Analytics** - Focus on "why" not just "what"
3. **Interpretability** - Explainable features and drivers
4. **Business Impact** - Revenue and retention metrics
5. **Production Quality** - Clean code, modular design

Perfect for:
- Big Tech internship applications (Microsoft, Google, Meta)
- Data Science portfolio projects
- Product Analytics case studies
- Interview preparation

---

Built with ❤️ for aspiring Data Scientists
