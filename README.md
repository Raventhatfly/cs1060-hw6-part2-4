# VOCA AI Dashboard

A comprehensive single-page dashboard system for executives, managers, and employees with AI-powered insights.

## Features

### Executive Dashboard (Fully Implemented)
- **Org Knowledge Base**: High-level synthesis of team dashboards with knowledge flow metrics
- **Culture Alignment**: AI-powered diagnostics showing mission, vision, and values alignment
- **Decision Readiness**: Real-time organizational intelligence via AI agents
- **Leadership Impact**: Insights into communication effectiveness and ripple effects
- **Succession & Risk Signals**: Early detection of talent misfits and cultural drift

### Manager Dashboard (Placeholder)
- Team orchestration features (to be implemented)

### Employee Dashboard (Placeholder)
- Personal growth tracking features (to be implemented)

## Installation

### Local Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Open your browser and navigate to:
```
http://localhost:5000
```

### Deploy to Vercel

1. Install Vercel CLI (if not already installed):
```bash
npm install -g vercel
```

2. Login to Vercel:
```bash
vercel login
```

3. Deploy the application:
```bash
vercel
```

4. For production deployment:
```bash
vercel --prod
```

The application will be deployed as a serverless function on Vercel.

## Technology Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Charts**: Chart.js
- **Design**: Modern gradient UI with responsive layout

## Usage

The dashboard features a role selector at the top allowing you to switch between:
- **Executive View**: Full command center with all metrics and insights
- **Manager View**: Placeholder for team management features
- **Employee View**: Placeholder for personal growth features

All views are accessible from a single page without navigation.

## Project Structure

```
hw6_4/
├── app.py                 # Flask application with API endpoints
├── templates/
│   └── dashboard.html     # Single-page dashboard UI
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## API Endpoints

- `GET /` - Main dashboard page
- `GET /api/executive` - Executive dashboard data
- `GET /api/manager` - Manager dashboard data (placeholder)
- `GET /api/employee` - Employee dashboard data (placeholder)

## Future Enhancements

- Implement manager dashboard features
- Implement employee dashboard features
- Add real-time data updates via WebSocket
- Integrate with actual AI/ML models
- Add user authentication and role-based access control
- Connect to database for persistent storage
