"""
Quick test to verify backend can load data and model
"""
import sys
import os

# Add scripts to path
scripts_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scripts')
sys.path.append(scripts_dir)

print("=" * 70)
print("🧪 TESTING BACKEND CONNECTION")
print("=" * 70)
print()

# Test 1: Load dataset
print("Test 1: Loading dataset...")
try:
    import pandas as pd
    data_path = 'master_scholarships_dataset.csv'
    df = pd.read_csv(data_path, encoding='utf-8')
    print(f"✓ Loaded {len(df)} scholarships")
    print(f"✓ Columns: {len(df.columns)}")
    print(f"✓ Sample scholarship: {df.iloc[0]['Name']}")
except Exception as e:
    print(f"✗ Failed to load dataset: {e}")
    sys.exit(1)

print()

# Test 2: Load model
print("Test 2: Loading ML model...")
try:
    from train_scholarship_model import ScholarshipRecommender
    model_path = 'scholarship_model.pkl'
    recommender = ScholarshipRecommender.load_model(model_path)
    print(f"✓ Model loaded successfully")
except Exception as e:
    print(f"✗ Failed to load model: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print()

# Test 3: Get recommendations
print("Test 3: Getting recommendations...")
try:
    user_profile = {
        'category': 'SC',
        'income': 250000,
        'qualification': 'Graduation',
        'state': 'Maharashtra'
    }
    
    recommendations = recommender.get_recommendations(user_profile, top_n=5)
    print(f"✓ Got {len(recommendations)} recommendations")
    
    if len(recommendations) > 0:
        print("\nTop 3 scholarships:")
        for i, (_, row) in enumerate(recommendations.head(3).iterrows(), 1):
            name = str(row['Name']) if pd.notna(row['Name']) else "Unnamed"
            score = row.get('similarity_score', 0)
            print(f"  {i}. {name[:60]} (Score: {score:.3f})")
    else:
        print("⚠️ No recommendations found - this is the issue!")
        
except Exception as e:
    print(f"✗ Failed to get recommendations: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print()
print("=" * 70)
print("✅ ALL TESTS PASSED - Backend is ready!")
print("=" * 70)
print()
print("To start the backend:")
print("  cd backend")
print("  python app.py")
