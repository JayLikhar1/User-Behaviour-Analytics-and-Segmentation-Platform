import React from "react";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { BarChart3, Users, TrendingUp, Target, ExternalLink, Play } from "lucide-react";

const Home = () => {
  const features = [
    {
      icon: <Users className="h-8 w-8 text-blue-600" />,
      title: "User Segmentation",
      description: "4 distinct behavioral segments: Power Users, Active Collaborators, Casual Users, and At-Risk Users",
      metrics: "5,000 users analyzed"
    },
    {
      icon: <TrendingUp className="h-8 w-8 text-green-600" />,
      title: "Churn Analysis",
      description: "Identify why users leave with interpretable ML feature importance analysis",
      metrics: "29% churn rate analyzed"
    },
    {
      icon: <BarChart3 className="h-8 w-8 text-purple-600" />,
      title: "Behavioral Analytics",
      description: "6 engineered features: engagement, consistency, collaboration depth, and more",
      metrics: "Real-time insights"
    },
    {
      icon: <Target className="h-8 w-8 text-orange-600" />,
      title: "Actionable Insights",
      description: "Segment-specific retention strategies with projected $2-5M ARR impact",
      metrics: "20-30% churn reduction"
    }
  ];

  const openStreamlitDashboard = () => {
    window.open('http://localhost:8502', '_blank');
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100">
      {/* Header */}
      <header className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <div className="bg-blue-600 p-2 rounded-lg">
                <BarChart3 className="h-6 w-6 text-white" />
              </div>
              <div>
                <h1 className="text-2xl font-bold text-gray-900">User Behavior Analytics</h1>
                <p className="text-sm text-gray-600">Segmentation & Churn Analysis Platform</p>
              </div>
            </div>
            <Badge variant="secondary" className="bg-green-100 text-green-800">
              Live Demo
            </Badge>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Hero Section */}
        <div className="text-center mb-12">
          <h2 className="text-4xl font-bold text-gray-900 mb-4">
            Microsoft-Style Product Analytics System
          </h2>
          <p className="text-xl text-gray-600 mb-8 max-w-3xl mx-auto">
            Understand user engagement patterns, identify churn risk, and generate actionable 
            product recommendations with interpretable machine learning.
          </p>
          
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Button 
              onClick={openStreamlitDashboard}
              size="lg" 
              className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-3"
            >
              <Play className="mr-2 h-5 w-5" />
              Launch Analytics Dashboard
            </Button>
            <Button 
              variant="outline" 
              size="lg"
              onClick={() => window.open('https://github.com', '_blank')}
              className="px-8 py-3"
            >
              <ExternalLink className="mr-2 h-5 w-5" />
              View Source Code
            </Button>
          </div>
        </div>

        {/* Key Metrics */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-12">
          <Card className="text-center">
            <CardContent className="pt-6">
              <div className="text-3xl font-bold text-blue-600 mb-2">5,000</div>
              <div className="text-sm text-gray-600">Users Analyzed</div>
            </CardContent>
          </Card>
          <Card className="text-center">
            <CardContent className="pt-6">
              <div className="text-3xl font-bold text-green-600 mb-2">4</div>
              <div className="text-sm text-gray-600">User Segments</div>
            </CardContent>
          </Card>
          <Card className="text-center">
            <CardContent className="pt-6">
              <div className="text-3xl font-bold text-purple-600 mb-2">29%</div>
              <div className="text-sm text-gray-600">Churn Rate</div>
            </CardContent>
          </Card>
          <Card className="text-center">
            <CardContent className="pt-6">
              <div className="text-3xl font-bold text-orange-600 mb-2">$2-5M</div>
              <div className="text-sm text-gray-600">Projected ARR Impact</div>
            </CardContent>
          </Card>
        </div>

        {/* Features Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mb-12">
          {features.map((feature, index) => (
            <Card key={index} className="hover:shadow-lg transition-shadow">
              <CardHeader>
                <div className="flex items-center space-x-3">
                  {feature.icon}
                  <div>
                    <CardTitle className="text-xl">{feature.title}</CardTitle>
                    <Badge variant="outline" className="mt-1">{feature.metrics}</Badge>
                  </div>
                </div>
              </CardHeader>
              <CardContent>
                <CardDescription className="text-base">
                  {feature.description}
                </CardDescription>
              </CardContent>
            </Card>
          ))}
        </div>

        {/* Key Findings */}
        <Card className="mb-12">
          <CardHeader>
            <CardTitle className="text-2xl">Key Findings</CardTitle>
            <CardDescription>
              Critical insights from the behavioral analysis
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="space-y-4">
                <div className="flex items-start space-x-3">
                  <div className="bg-blue-100 p-2 rounded-full">
                    <TrendingUp className="h-4 w-4 text-blue-600" />
                  </div>
                  <div>
                    <h4 className="font-semibold">Consistency > Volume</h4>
                    <p className="text-sm text-gray-600">
                      Users active 20+ days have {"<"}10% churn vs 60%+ for users active {"<"}10 days
                    </p>
                  </div>
                </div>
                <div className="flex items-start space-x-3">
                  <div className="bg-green-100 p-2 rounded-full">
                    <Users className="h-4 w-4 text-green-600" />
                  </div>
                  <div>
                    <h4 className="font-semibold">Feature Discovery Matters</h4>
                    <p className="text-sm text-gray-600">
                      Multi-feature users have 40% lower churn than single-feature users
                    </p>
                  </div>
                </div>
              </div>
              <div className="space-y-4">
                <div className="flex items-start space-x-3">
                  <div className="bg-purple-100 p-2 rounded-full">
                    <Target className="h-4 w-4 text-purple-600" />
                  </div>
                  <div>
                    <h4 className="font-semibold">Collaboration = Stickiness</h4>
                    <p className="text-sm text-gray-600">
                      High collaboration depth users are deeply embedded in workflows
                    </p>
                  </div>
                </div>
                <div className="flex items-start space-x-3">
                  <div className="bg-orange-100 p-2 rounded-full">
                    <BarChart3 className="h-4 w-4 text-orange-600" />
                  </div>
                  <div>
                    <h4 className="font-semibold">Early Warning Signals</h4>
                    <p className="text-sm text-gray-600">
                      Declining consistency appears 2-3 weeks before churn
                    </p>
                  </div>
                </div>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* CTA Section */}
        <div className="text-center bg-blue-50 rounded-lg p-8">
          <h3 className="text-2xl font-bold text-gray-900 mb-4">
            Ready to Explore the Analytics?
          </h3>
          <p className="text-gray-600 mb-6 max-w-2xl mx-auto">
            Access the full interactive dashboard with detailed user segmentation, 
            churn analysis, and actionable business recommendations.
          </p>
          <Button 
            onClick={openStreamlitDashboard}
            size="lg" 
            className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-3"
          >
            <ExternalLink className="mr-2 h-5 w-5" />
            Open Streamlit Dashboard
          </Button>
          <p className="text-sm text-gray-500 mt-3">
            Dashboard runs on localhost:8502
          </p>
        </div>
      </main>

      {/* Footer */}
      <footer className="bg-white border-t mt-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="text-center text-gray-600">
            <p>Built for aspiring Data Scientists</p>
            <p className="text-sm mt-2">
              Demonstrates product thinking, interpretable ML, and business impact quantification
            </p>
          </div>
        </div>
      </footer>
    </div>
  );
};

function App() {
  return (
    <div className="App">
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<Home />} />
        </Routes>
      </BrowserRouter>
    </div>
  );
}

export default App;
