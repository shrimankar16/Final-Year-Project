"""
Flask Backend API for Scholarship Recommendation System
Serves ML model predictions and scholarship data
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import pickle
import sys
import os

# Add scripts directory to path
scripts_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts')
sys.path.append(scripts_dir)
from train_scholarship_model import ScholarshipRecommender

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Global variables
recommender = None
df = None

def load_model():
    """Load the trained model and dataset"""
    global recommender, df
    
    # Get paths relative to backend directory
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    model_path = os.path.join(project_root, 'data', 'scholarship_model.pkl')
    data_path = os.path.join(project_root, 'data', 'master_scholarships_dataset.csv')
    
    print(f"Loading model from: {model_path}")
    print(f"Loading data from: {data_path}")
    
    try:
        recommender = ScholarshipRecommender.load_model(model_path)
        df = pd.read_csv(data_path, encoding='utf-8')
        print(f"✓ Model and dataset loaded successfully!")
        print(f"✓ Total scholarships: {len(df)}")
        print(f"✓ Sample categories: {df['Category'].value_counts().head(3).to_dict()}")
        return True
    except Exception as e:
        print(f"✗ Error loading model: {e}")
        import traceback
        traceback.print_exc()
        return False

@app.route('/')
def home():
    """Health check endpoint"""
    return jsonify({
        'status': 'online',
        'message': 'Scholarship Recommendation API',
        'total_scholarships': len(df) if df is not None else 0
    })

@app.route('/api/scholarships', methods=['GET'])
def get_all_scholarships():
    """Get all scholarships with optional filters"""
    try:
        # Get query parameters
        category = request.args.get('category', '')
        state = request.args.get('state', '')
        search = request.args.get('search', '')
        limit = int(request.args.get('limit', 50))
        
        result_df = df.copy()
        
        # Apply filters
        if category and category.lower() != 'all':
            result_df = result_df[
                result_df['Category'].str.contains(category, case=False, na=False)
            ]
        
        if state and state.lower() != 'all':
            result_df = result_df[
                result_df['State'].str.contains(state, case=False, na=False)
            ]
        
        if search:
            mask = (
                result_df['Name'].str.contains(search, case=False, na=False) |
                result_df['Description'].str.contains(search, case=False, na=False) |
                result_df['Tags'].str.contains(search, case=False, na=False)
            )
            result_df = result_df[mask]
        
        # Limit results
        result_df = result_df.head(limit)
        
        # Convert to JSON-friendly format
        scholarships = []
        for _, row in result_df.iterrows():
            scholarships.append({
                'id': int(row['ID']) if pd.notna(row['ID']) else 0,
                'name': str(row['Name']) if pd.notna(row['Name']) else '',
                'description': str(row['Description'])[:500] if pd.notna(row['Description']) else '',
                'category': str(row['Category']) if pd.notna(row['Category']) else '',
                'state': str(row['State']) if pd.notna(row['State']) else '',
                'qualification': str(row['Qualification']) if pd.notna(row['Qualification']) else '',
                'income': str(row['Income']) if pd.notna(row['Income']) else '',
                'benefit': str(row['Benefit'])[:300] if pd.notna(row['Benefit']) else '',
                'eligibility': str(row['Eligibility'])[:300] if pd.notna(row['Eligibility']) else '',
                'applicationLink': str(row['Application_Link']) if pd.notna(row['Application_Link']) else '',
                'type': str(row['Type']) if pd.notna(row['Type']) else '',
                'provider': str(row['Provider']) if pd.notna(row['Provider']) else '',
                'tags': str(row['Tags']) if pd.notna(row['Tags']) else ''
            })
        
        return jsonify({
            'success': True,
            'count': len(scholarships),
            'scholarships': scholarships
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/recommend', methods=['POST'])
def get_recommendations():
    """Get personalized scholarship recommendations"""
    try:
        data = request.json
        
        # Extract user profile - handle income as string or number
        income_value = data.get('income', '0')
        if isinstance(income_value, str):
            # Try to extract numeric value from string like "Below 1 Lakh"
            import re
            match = re.search(r'(\d+)', income_value.replace(',', ''))
            income_numeric = int(match.group(1)) * 100000 if match else 0  # Convert to rupees
        else:
            income_numeric = int(income_value)
        
        user_profile = {
            'category': data.get('category', 'all'),
            'income': income_numeric,
            'qualification': data.get('qualification', ''),
            'state': data.get('state', 'All India')
        }
        
        top_n = int(data.get('limit', 20))
        
        # Get recommendations
        recommendations = recommender.get_recommendations(user_profile, top_n=top_n)
        
        # Format results
        results = []
        for _, row in recommendations.iterrows():
            results.append({
                'id': int(row['ID']) if pd.notna(row['ID']) else 0,
                'name': str(row['Name']) if pd.notna(row['Name']) else '',
                'description': str(row['Description'])[:500] if pd.notna(row['Description']) else '',
                'category': str(row['Category']) if pd.notna(row['Category']) else '',
                'state': str(row['State']) if pd.notna(row['State']) else '',
                'qualification': str(row['Qualification']) if pd.notna(row['Qualification']) else '',
                'income': str(row['Income']) if pd.notna(row['Income']) else '',
                'benefit': str(row['Benefit'])[:300] if pd.notna(row['Benefit']) else '',
                'eligibility': str(row['Eligibility'])[:300] if pd.notna(row['Eligibility']) else '',
                'applicationLink': str(row['Application_Link']) if pd.notna(row['Application_Link']) else '',
                'type': str(row['Type']) if pd.notna(row['Type']) else '',
                'provider': str(row['Provider']) if pd.notna(row['Provider']) else '',
                'tags': str(row['Tags']) if pd.notna(row['Tags']) else '',
                'score': float(row['similarity_score']) if 'similarity_score' in row else 0
            })
        
        return jsonify({
            'success': True,
            'count': len(results),
            'userProfile': user_profile,
            'recommendations': results
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/scholarship/<int:scholarship_id>', methods=['GET'])
def get_scholarship_detail(scholarship_id):
    """Get detailed information about a specific scholarship"""
    try:
        scholarship = df[df['ID'] == scholarship_id]
        
        if scholarship.empty:
            return jsonify({
                'success': False,
                'error': 'Scholarship not found'
            }), 404
        
        row = scholarship.iloc[0]
        
        detail = {
            'id': int(row['ID']) if pd.notna(row['ID']) else 0,
            'name': str(row['Name']) if pd.notna(row['Name']) else '',
            'description': str(row['Description']) if pd.notna(row['Description']) else '',
            'category': str(row['Category']) if pd.notna(row['Category']) else '',
            'state': str(row['State']) if pd.notna(row['State']) else '',
            'qualification': str(row['Qualification']) if pd.notna(row['Qualification']) else '',
            'income': str(row['Income']) if pd.notna(row['Income']) else '',
            'benefit': str(row['Benefit']) if pd.notna(row['Benefit']) else '',
            'eligibility': str(row['Eligibility']) if pd.notna(row['Eligibility']) else '',
            'applicationProcess': str(row['Application_Process']) if pd.notna(row['Application_Process']) else '',
            'applicationLink': str(row['Application_Link']) if pd.notna(row['Application_Link']) else '',
            'documents': str(row['Documents']) if pd.notna(row['Documents']) else '',
            'level': str(row['Level']) if pd.notna(row['Level']) else '',
            'type': str(row['Type']) if pd.notna(row['Type']) else '',
            'provider': str(row['Provider']) if pd.notna(row['Provider']) else '',
            'tags': str(row['Tags']) if pd.notna(row['Tags']) else '',
            'source': str(row['Source']) if pd.notna(row['Source']) else ''
        }
        
        return jsonify({
            'success': True,
            'scholarship': detail
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/stats', methods=['GET'])
def get_statistics():
    """Get statistics about scholarships"""
    try:
        stats = {
            'total_scholarships': len(df),
            'by_category': df['Category'].value_counts().head(10).to_dict(),
            'by_state': df['State'].value_counts().head(10).to_dict(),
            'by_type': df['Type'].value_counts().to_dict(),
            'maharashtra_specific': int(df['Maharashtra_Specific'].sum()) if 'Maharashtra_Specific' in df.columns else 0,
            'all_india': len(df) - (int(df['Maharashtra_Specific'].sum()) if 'Maharashtra_Specific' in df.columns else 0)
        }
        
        return jsonify({
            'success': True,
            'stats': stats
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    print("=" * 70)
    print("🚀 SCHOLARSHIP RECOMMENDATION API SERVER")
    print("=" * 70)
    print()
    
    # Load model
    if load_model():
        print(f"✓ Serving {len(df)} scholarships")
        print()
        print("📡 API Endpoints:")
        print("   GET  /                           - Health check")
        print("   GET  /api/scholarships           - Get all scholarships")
        print("   POST /api/recommend              - Get recommendations")
        print("   GET  /api/scholarship/<id>       - Get scholarship detail")
        print("   GET  /api/stats                  - Get statistics")
        print()
        print("=" * 70)
        print("🌐 Starting server on http://localhost:5000")
        print("=" * 70)
        print()
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("✗ Failed to load model. Exiting...")
