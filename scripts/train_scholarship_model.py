"""
Machine Learning Model Training for Scholarship Recommendation System
Uses TF-IDF and content-based filtering for intelligent scholarship matching
"""

import pandas as pd
import numpy as np
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import warnings
warnings.filterwarnings('ignore')

class ScholarshipRecommender:
    def __init__(self):
        self.df = None
        self.tfidf_vectorizer = None
        self.tfidf_matrix = None
        self.feature_columns = []
        
    def load_data(self, filepath='../data/master_scholarships_dataset.csv'):
        """Load the master dataset"""
        print("📂 Loading master dataset...")
        self.df = pd.read_csv(filepath, encoding='utf-8')
        print(f"✓ Loaded {len(self.df)} scholarships")
        return self.df
    
    def create_combined_features(self):
        """Create combined text features for TF-IDF"""
        print("\n🔧 Creating combined features...")
        
        # Combine relevant text fields
        self.df['combined_features'] = (
            self.df['Name'].fillna('') + ' ' +
            self.df['Description'].fillna('') + ' ' +
            self.df['Category'].fillna('') + ' ' +
            self.df['Qualification'].fillna('') + ' ' +
            self.df['Eligibility'].fillna('') + ' ' +
            self.df['Tags'].fillna('') + ' ' +
            self.df['Level'].fillna('') + ' ' +
            self.df['Type'].fillna('') + ' ' +
            self.df['State'].fillna('')
        )
        
        print(f"✓ Combined features created for {len(self.df)} records")
    
    def train_tfidf_model(self):
        """Train TF-IDF vectorizer"""
        print("\n🤖 Training TF-IDF model...")
        
        # Initialize TF-IDF vectorizer
        self.tfidf_vectorizer = TfidfVectorizer(
            max_features=5000,
            stop_words='english',
            ngram_range=(1, 2),
            min_df=1,
            max_df=0.8
        )
        
        # Fit and transform
        self.tfidf_matrix = self.tfidf_vectorizer.fit_transform(
            self.df['combined_features']
        )
        
        print(f"✓ TF-IDF matrix shape: {self.tfidf_matrix.shape}")
        print(f"✓ Vocabulary size: {len(self.tfidf_vectorizer.vocabulary_)}")
    
    def get_recommendations(self, user_profile, top_n=10):
        """
        Get scholarship recommendations based on user profile
        
        user_profile: dict with keys like:
            - category: str (SC, ST, OBC, etc.)
            - income: int
            - qualification: str (SSC, HSC, Graduation, etc.)
            - state: str
        """
        # Create user query string
        query = f"{user_profile.get('category', '')} {user_profile.get('qualification', '')} {user_profile.get('state', '')}"
        
        # Transform query
        query_vector = self.tfidf_vectorizer.transform([query])
        
        # Calculate cosine similarity
        similarities = cosine_similarity(query_vector, self.tfidf_matrix).flatten()
        
        # Filter based on income eligibility
        income = user_profile.get('income', 0)
        eligible_mask = (self.df['Income_Numeric'] == 0) | (self.df['Income_Numeric'] >= income)
        
        # Apply filters
        similarities[~eligible_mask] = 0
        
        # Get top N indices
        top_indices = similarities.argsort()[-top_n:][::-1]
        
        # Get recommendations
        recommendations = self.df.iloc[top_indices].copy()
        recommendations['similarity_score'] = similarities[top_indices]
        
        return recommendations
    
    def save_model(self, filename='../data/scholarship_model.pkl'):
        """Save the trained model"""
        print(f"\n💾 Saving model to {filename}...")
        
        model_data = {
            'df': self.df,
            'tfidf_vectorizer': self.tfidf_vectorizer,
            'tfidf_matrix': self.tfidf_matrix,
            'feature_columns': self.feature_columns
        }
        
        with open(filename, 'wb') as f:
            pickle.dump(model_data, f)
        
        print(f"✓ Model saved successfully!")
    
    @staticmethod
    def load_model(filename='../data/scholarship_model.pkl'):
        """Load a trained model"""
        print(f"📂 Loading model from {filename}...")
        
        with open(filename, 'rb') as f:
            model_data = pickle.load(f)
        
        recommender = ScholarshipRecommender()
        recommender.df = model_data['df']
        recommender.tfidf_vectorizer = model_data['tfidf_vectorizer']
        recommender.tfidf_matrix = model_data['tfidf_matrix']
        recommender.feature_columns = model_data['feature_columns']
        
        print(f"✓ Model loaded successfully!")
        return recommender

def main():
    print("=" * 70)
    print("🎓 SCHOLARSHIP RECOMMENDATION MODEL TRAINER")
    print("=" * 70)
    print()
    
    # Initialize recommender
    recommender = ScholarshipRecommender()
    
    # Load data
    recommender.load_data('../data/master_scholarships_dataset.csv')
    
    # Create features
    recommender.create_combined_features()
    
    # Train model
    recommender.train_tfidf_model()
    
    # Save model
    recommender.save_model('../data/scholarship_model.pkl')
    
    print()
    print("=" * 70)
    print("✅ MODEL TRAINING COMPLETE!")
    print("=" * 70)
    print()
    
    # Test the model
    print("🧪 Testing model with sample user profile...")
    print("-" * 70)
    
    test_profiles = [
        {
            'category': 'SC',
            'income': 250000,
            'qualification': 'Graduation',
            'state': 'Maharashtra'
        },
        {
            'category': 'OBC',
            'income': 150000,
            'qualification': 'HSC',
            'state': 'All India'
        },
        {
            'category': 'all',
            'income': 800000,
            'qualification': 'Engineering',
            'state': 'Maharashtra'
        }
    ]
    
    for i, profile in enumerate(test_profiles, 1):
        print(f"\n📋 Test Case {i}:")
        print(f"   Category: {profile['category']}")
        print(f"   Income: ₹{profile['income']:,}")
        print(f"   Qualification: {profile['qualification']}")
        print(f"   State: {profile['state']}")
        
        recommendations = recommender.get_recommendations(profile, top_n=5)
        
        print(f"\n   🎯 Top 3 Recommendations:")
        for idx, (_, row) in enumerate(recommendations.head(3).iterrows(), 1):
            name = str(row['Name']) if pd.notna(row['Name']) else "Unnamed Scholarship"
            state = str(row['State']) if pd.notna(row['State']) else "N/A"
            print(f"      {idx}. {name[:60]}...")
            print(f"         Score: {row['similarity_score']:.4f} | State: {state}")
    
    print()
    print("=" * 70)
    print("🎉 Model is ready for deployment!")
    print("=" * 70)

if __name__ == "__main__":
    main()
