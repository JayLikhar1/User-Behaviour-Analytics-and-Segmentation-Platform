# Deployment Guide

## 🚀 Quick Deployment Options

### Option 1: Streamlit Cloud + Vercel (Recommended)

#### Backend (Streamlit Cloud)
1. Visit [share.streamlit.io](https://share.streamlit.io)
2. Sign in with GitHub
3. Click "New app"
4. Repository: `JayLikhar1/User-Behaviour-Analytics-and-Segmentation-Platform`
5. Branch: `main`
6. Main file path: `backend/app.py`
7. Click "Deploy!"

#### Frontend (Vercel)
1. Visit [vercel.com](https://vercel.com)
2. Sign in with GitHub
3. Click "New Project"
4. Import: `JayLikhar1/User-Behaviour-Analytics-and-Segmentation-Platform`
5. Framework: "Create React App"
6. Root Directory: `frontend`
7. Add Environment Variable:
   - `REACT_APP_STREAMLIT_URL`: `https://your-streamlit-app.streamlit.app`
8. Click "Deploy"

### Option 2: Railway (Full-Stack)

#### Deploy Backend
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login to Railway
railway login

# Deploy backend
cd backend
railway init
railway up
```

#### Deploy Frontend
```bash
# Deploy frontend
cd frontend
railway init
railway up
```

### Option 3: Render (Full-Stack)

#### Backend Deployment
1. Visit [render.com](https://render.com)
2. Connect GitHub repository
3. Create "Web Service"
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `streamlit run app.py --server.port $PORT`
6. Environment: Python 3

#### Frontend Deployment
1. Create "Static Site"
2. Build Command: `npm install && npm run build`
3. Publish Directory: `build`
4. Environment Variables:
   - `REACT_APP_STREAMLIT_URL`: Your backend URL

### Option 4: Heroku (Full-Stack)

#### Backend (Heroku)
```bash
# Install Heroku CLI
# Create Procfile
echo "web: streamlit run app.py --server.port \$PORT --server.address 0.0.0.0" > backend/Procfile

# Deploy
cd backend
heroku create your-analytics-backend
git subtree push --prefix=backend heroku main
```

#### Frontend (Netlify)
1. Visit [netlify.com](https://netlify.com)
2. Connect GitHub repository
3. Build settings:
   - Base directory: `frontend`
   - Build command: `npm run build`
   - Publish directory: `frontend/build`

## 🌐 Live URLs (Update after deployment)

- **Frontend**: https://your-frontend.vercel.app
- **Backend**: https://your-backend.streamlit.app

## 🔧 Environment Variables

### Frontend (.env)
```
REACT_APP_STREAMLIT_URL=https://your-backend.streamlit.app
```

### Backend (.env)
```
# No additional environment variables needed for basic deployment
```

## 📱 Mobile Optimization

The platform is already mobile-responsive with:
- Tailwind CSS responsive design
- Touch-friendly interactions
- Optimized layouts for all screen sizes

## 🔒 Security Considerations

- All deployments use HTTPS by default
- No sensitive data exposed in frontend
- Streamlit handles authentication if needed
- CORS configured for cross-origin requests

## 📊 Performance Optimization

- React app uses code splitting
- Streamlit caching for data processing
- CDN delivery for static assets
- Optimized bundle sizes

## 🐛 Troubleshooting

### Common Issues:
1. **Build Failures**: Check requirements.txt and package.json
2. **CORS Errors**: Update Streamlit CORS settings
3. **Environment Variables**: Ensure all URLs are correctly set
4. **Memory Limits**: Consider upgrading hosting plans for large datasets

### Debug Commands:
```bash
# Test local builds
cd frontend && npm run build
cd backend && streamlit run app.py

# Check logs
railway logs  # For Railway
heroku logs --tail  # For Heroku
```

## 📈 Monitoring & Analytics

Consider adding:
- Google Analytics for frontend
- Streamlit analytics for backend usage
- Error tracking (Sentry)
- Performance monitoring

## 🚀 CI/CD Pipeline (Optional)

Create `.github/workflows/deploy.yml` for automatic deployments:
```yaml
name: Deploy
on:
  push:
    branches: [main]
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to Vercel
        uses: amondnet/vercel-action@v20
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.ORG_ID }}
          vercel-project-id: ${{ secrets.PROJECT_ID }}
          working-directory: ./frontend
```