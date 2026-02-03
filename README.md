# User Behavior Analytics & Segmentation Platform

<div align="center">

**A Microsoft-Style Product Analytics System for User Retention & Growth**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![React](https://img.shields.io/badge/React-18+-61DAFB.svg)](https://reactjs.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.3+-orange.svg)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

[Live Demo](#) | [Documentation](#) | [Report Bug](#) | [Request Feature](#)

</div>

---

## 🎯 Overview

This project is an **end-to-end user behavior analytics platform** that analyzes user engagement patterns, identifies churn risk, and generates actionable product recommendations. Built with Microsoft-style product analytics in mind, it demonstrates **product thinking, not just technical skills**.

The platform focuses on **understanding WHY users churn** rather than just predicting who will churn, making it immediately actionable for product teams.

### 🎥 Screenshots

![Frontend Landing Page](https://via.placeholder.com/800x400?text=Frontend+Landing+Page)
![Streamlit Dashboard](https://via.placeholder.com/800x400?text=Streamlit+Analytics+Dashboard)

---

## ✨ Key Features

### 🔍 Comprehensive Analytics
- **User Activity Analysis**: Deep dive into engagement patterns
- **Churn Driver Identification**: Understand root causes of churn
- **Behavioral Segmentation**: 4 distinct user segments with unique characteristics
- **Early Warning Signals**: Identify at-risk users before they churn

### 📊 Dual Interface
- **React Frontend**: Modern landing page with project overview and key metrics
- **Streamlit Dashboard**: Interactive analytics platform with detailed insights

### 🎯 Product-Focused Insights
- Segment-specific retention strategies
- Product-level improvement recommendations
- Metrics to track for each initiative
- Expected impact assessments

---

## 🛠️ Technology Stack

### Frontend
- **React 18+** with modern hooks
- **Tailwind CSS** for styling
- **shadcn/ui** component library
- **Lucide React** for icons
- **React Router** for navigation

### Backend & Analytics
- **Python 3.8+** for data processing
- **Streamlit** for interactive dashboard
- **Pandas & NumPy** for data manipulation
- **Scikit-learn** for machine learning
- **Plotly** for interactive visualizations
- **Seaborn & Matplotlib** for statistical plots

### Machine Learning
- **KMeans Clustering** for user segmentation
- **Random Forest** for feature importance
- **Feature Engineering** for behavioral metrics

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Node.js 16+ and npm
- Git

### 1. Clone the Repository
```bash
git clone https://github.com/JayLikhar1/User-Behaviour-Analytics-and-Segmentation-Platform.git
cd User-Behaviour-Analytics-and-Segmentation-Platform
```

### 2. Backend Setup (Streamlit Dashboard)
```bash
cd backend
pip install -r requirements_minimal.txt
streamlit run app.py
```
Dashboard will be available at: `http://localhost:8502`

### 3. Frontend Setup (React App)
```bash
cd frontend
npm install --legacy-peer-deps
npm start
```
Frontend will be available at: `http://localhost:3000`

---

## 📊 What You'll See

### React Frontend (http://localhost:3000)
- **Professional Landing Page**: Clean overview of the analytics platform
- **Key Metrics Display**: Visual summary of important statistics
- **Feature Breakdown**: Detailed explanation of capabilities
- **Direct Integration**: Button to launch the Streamlit dashboard

### Streamlit Dashboard (http://localhost:8502)
The dashboard includes 7 comprehensive sections:

1. **Overview** - Executive summary with key metrics
2. **User Activity** - Detailed activity analysis
3. **Churn Analysis** - Churn drivers and warning signals
4. **Segmentation** - User segments and profiles
5. **Recommendations** - Actionable strategies
6. **Feature Engineering** - Explanation of features
7. **About** - Full documentation

---

## 📈 Key Insights & Findings

### 🎯 User Segments Identified
| Segment | Size | Churn Rate | Characteristics |
|---------|------|------------|----------------|
| **Power Users** | ~15% | 5-10% | High engagement, very consistent, heavy communicators |
| **Active Collaborators** | ~35% | 15-20% | Regular engagement, strong collaboration, moderate consistency |
| **Casual Users** | ~30% | 30-40% | Low engagement, irregular usage, minimal collaboration |
| **At-Risk Users** | ~20% | 60-75% | Very low engagement, sporadic usage, minimal activity |

### 🔍 Critical Findings
1. **Consistency > Volume**: Regular engagement is a stronger retention signal than sporadic high activity
2. **Feature Discovery Matters**: Multi-feature users have 40% lower churn than single-feature users
3. **Collaboration = Stickiness**: High collaboration depth users are deeply embedded in workflows
4. **Early Warning Signals**: Declining consistency appears 2-3 weeks before churn

### 💰 Business Impact
- **Projected Churn Reduction**: 20-30% overall improvement
- **Revenue Impact**: $2-5M ARR saved (for 10,000 user base)
- **Segment Upgrades**: 10% casual → active upgrade potential

---

## 🔧 Project Structure

```
├── backend/                 # Python analytics backend
│   ├── app.py              # Main Streamlit dashboard
│   ├── data_simulation.py  # User behavior data generation
│   ├── feature_engineering.py # Feature creation
│   ├── segmentation.py     # User clustering
│   ├── churn_analysis.py   # Churn driver analysis
│   ├── insights.py         # Business recommendations
│   └── data/               # Generated datasets
├── frontend/               # React frontend
│   ├── src/
│   │   ├── App.js         # Main React application
│   │   └── components/    # UI components (shadcn/ui)
│   └── public/            # Static assets
├── tests/                 # Test files
└── README.md             # This file
```

---

## 🎓 Educational Value

This project demonstrates:

### 📚 Technical Skills
- **End-to-End ML Pipeline**: From data generation to insights
- **Full-Stack Development**: React frontend + Python backend
- **Data Science**: Feature engineering, clustering, statistical analysis
- **Visualization**: Interactive dashboards and charts

### 💼 Business Skills
- **Product Analytics**: Focus on "why" not just "what"
- **Interpretability**: Explainable features and drivers
- **Business Impact**: Revenue and retention metrics
- **Strategic Thinking**: Segment-specific recommendations

### 🎯 Perfect For
- Big Tech internship applications (Microsoft, Google, Meta)
- Data Science portfolio projects
- Product Analytics case studies
- Interview preparation and technical discussions

---

## 🔄 Running Individual Modules

Generate new data:
```bash
cd backend
python data_simulation.py
```

Run analysis scripts individually:
```bash
python feature_engineering.py
python eda.py
python segmentation.py
python churn_analysis.py
python insights.py
```

Test the platform:
```bash
python test_platform.py
```

---

## 📝 Resume & Interview Prep

### 🎤 2-Minute Project Pitch
> "I built a user behavior analytics platform to understand why users churn from a collaboration product similar to Microsoft Teams, focusing on interpretable insights rather than black-box predictions. Using simulated but realistic data for 5,000 users, I engineered six behavioral features and identified four distinct user segments with churn rates ranging from 5% to 75%. The key finding was that consistency matters more than volume - users active 20+ days had under 10% churn versus 60%+ for sporadic users. This insight drove segment-specific recommendations that project a reduction in churn from 28% to 20%, potentially saving $2-5M in annual recurring revenue."

### 🏆 Skills Demonstrated
✅ End-to-end ML pipeline  
✅ Feature engineering  
✅ Clustering & segmentation  
✅ Interpretable ML  
✅ Business impact quantification  
✅ Product thinking  
✅ Full-stack development  
✅ Data visualization  

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Setup
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 📧 Contact

**Jay Likhar**
- GitHub: [@JayLikhar1](https://github.com/JayLikhar1)
- LinkedIn: [Connect with me](https://linkedin.com/in/jaylikhar)

**Project Link:** [https://github.com/JayLikhar1/User-Behaviour-Analytics-and-Segmentation-Platform](https://github.com/JayLikhar1/User-Behaviour-Analytics-and-Segmentation-Platform)

---

<div align="center">

**⭐ Star this repo if you find it helpful! ⭐**

Built for aspiring Data Scientists and Product Analysts

</div>
