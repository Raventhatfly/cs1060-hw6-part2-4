from flask import Flask, render_template, jsonify
import os

# Get the absolute path to the templates directory
template_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'templates')

app = Flask(__name__, template_folder=template_dir)

# Simulated data for executive dashboard
def generate_executive_data():
    """Generate AI-powered insights for executive dashboard"""
    return {
        'org_knowledge_base': {
            'total_teams': 12,
            'total_employees': 156,
            'knowledge_articles': 2847,
            'recent_insights': [
                {'team': 'Engineering', 'insight': 'High innovation velocity, knowledge sharing up 34%', 'status': 'positive'},
                {'team': 'Sales', 'insight': 'Customer feedback integration improved by 28%', 'status': 'positive'},
                {'team': 'Product', 'insight': 'Cross-functional collaboration needs attention', 'status': 'warning'},
                {'team': 'Marketing', 'insight': 'Brand alignment score: 92%', 'status': 'positive'}
            ],
            'knowledge_flow': {
                'top_down': 87,
                'bottom_up': 76,
                'cross_functional': 82
            }
        },
        'culture_alignment': {
            'overall_score': 88,
            'mission_alignment': 91,
            'vision_alignment': 86,
            'values_alignment': 87,
            'trends': [
                {'month': 'Jun', 'score': 82},
                {'month': 'Jul', 'score': 84},
                {'month': 'Aug', 'score': 86},
                {'month': 'Sep', 'score': 87},
                {'month': 'Oct', 'score': 88}
            ],
            'team_breakdown': [
                {'team': 'Engineering', 'score': 92, 'change': '+3'},
                {'team': 'Sales', 'score': 89, 'change': '+5'},
                {'team': 'Product', 'score': 84, 'change': '-2'},
                {'team': 'Marketing', 'score': 90, 'change': '+4'},
                {'team': 'Operations', 'score': 86, 'change': '+1'}
            ],
            'ai_diagnostics': [
                {'insight': 'Strong mission embodiment across all departments', 'severity': 'positive'},
                {'insight': 'Product team showing signs of value misalignment - recommend culture workshop', 'severity': 'warning'},
                {'insight': 'Leadership communication resonating well with 89% of employees', 'severity': 'positive'}
            ]
        },
        'decision_readiness': {
            'intelligence_score': 94,
            'data_completeness': 96,
            'real_time_insights': 12,
            'active_ai_agents': 8,
            'recent_queries': [
                {'query': 'Market expansion readiness assessment', 'confidence': 92, 'time': '2 hours ago'},
                {'query': 'Q4 resource allocation optimization', 'confidence': 88, 'time': '5 hours ago'},
                {'query': 'Competitor analysis synthesis', 'confidence': 95, 'time': '1 day ago'}
            ],
            'strategic_recommendations': [
                {'title': 'Accelerate Product Launch', 'confidence': 91, 'impact': 'High', 'urgency': 'Medium'},
                {'title': 'Expand Engineering Team', 'confidence': 87, 'impact': 'High', 'urgency': 'High'},
                {'title': 'Revise Marketing Strategy', 'confidence': 84, 'impact': 'Medium', 'urgency': 'Low'}
            ]
        },
        'leadership_impact': {
            'communication_reach': 94,
            'message_clarity': 89,
            'action_alignment': 86,
            'recent_communications': [
                {'type': 'All-Hands', 'date': '3 days ago', 'engagement': 92, 'sentiment': 'Very Positive'},
                {'type': 'Strategy Update', 'date': '1 week ago', 'engagement': 88, 'sentiment': 'Positive'},
                {'type': 'Vision Refresh', 'date': '2 weeks ago', 'engagement': 95, 'sentiment': 'Very Positive'}
            ],
            'ripple_effects': [
                {'action': 'New OKR Framework', 'adoption_rate': 87, 'team_impact': 'High', 'culture_shift': '+5%'},
                {'action': 'Transparency Initiative', 'adoption_rate': 93, 'team_impact': 'Very High', 'culture_shift': '+8%'},
                {'action': 'Innovation Time Policy', 'adoption_rate': 78, 'team_impact': 'Medium', 'culture_shift': '+3%'}
            ],
            'leadership_sentiment': {
                'trust': 91,
                'inspiration': 88,
                'clarity': 89,
                'accessibility': 85
            }
        },
        'succession_risk': {
            'overall_risk_level': 'Low',
            'talent_misfits': 3,
            'cultural_drift_alerts': 2,
            'bottleneck_warnings': 1,
            'critical_alerts': [
                {'type': 'Talent Misfit', 'employee': 'Senior Engineer (Team B)', 'risk': 'Medium', 'action': 'Career realignment discussion recommended'},
                {'type': 'Cultural Drift', 'team': 'Product Team', 'risk': 'Medium', 'action': 'Values workshop scheduled'},
                {'type': 'Bottleneck', 'area': 'Design Approvals', 'risk': 'Low', 'action': 'Process optimization in progress'}
            ],
            'succession_readiness': [
                {'role': 'VP Engineering', 'readiness': 92, 'candidates': 2, 'timeline': '6 months'},
                {'role': 'Head of Sales', 'readiness': 78, 'candidates': 1, 'timeline': '12 months'},
                {'role': 'Product Director', 'readiness': 85, 'candidates': 3, 'timeline': '9 months'}
            ],
            'retention_risk': {
                'high_performers_at_risk': 2,
                'flight_risk_score': 12,
                'engagement_trend': 'Improving'
            }
        }
    }

def generate_manager_data():
    """Placeholder data for manager dashboard"""
    return {
        'team_overview': {
            'team_size': 8,
            'active_projects': 5,
            'team_health': 87
        },
        'placeholder_message': 'Manager features will be implemented in future iterations'
    }

def generate_employee_data():
    """Placeholder data for employee dashboard"""
    return {
        'personal_growth': {
            'skills_developed': 12,
            'goals_completed': 8,
            'growth_score': 84
        },
        'placeholder_message': 'Employee features will be implemented in future iterations'
    }

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('dashboard.html')

@app.route('/api/executive')
def get_executive_data():
    """API endpoint for executive dashboard data"""
    return jsonify(generate_executive_data())

@app.route('/api/manager')
def get_manager_data():
    """API endpoint for manager dashboard data"""
    return jsonify(generate_manager_data())

@app.route('/api/employee')
def get_employee_data():
    """API endpoint for employee dashboard data"""
    return jsonify(generate_employee_data())

# This is required for Vercel to work with Flask
# The variable name must match what Vercel expects
