"""
Master Dataset Builder for Scholarship Recommendation System
Combines education-related datasets from separated_datasets, Maharashtra scholarships, and Scholors.csv
Removes duplicates and creates a unified master dataset
"""

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

def clean_text(text):
    """Clean and normalize text data"""
    if pd.isna(text):
        return ""
    return str(text).strip()

def normalize_columns(df, column_mapping):
    """Normalize column names across different datasets"""
    df_copy = df.copy()
    
    # Rename columns based on mapping
    for old_col, new_col in column_mapping.items():
        if old_col in df_copy.columns:
            df_copy.rename(columns={old_col: new_col}, inplace=True)
    
    return df_copy

def load_education_datasets():
    """Load education-related CSV files from separated_datasets"""
    base_path = "DATA/separated_datasets/"
    
    education_files = [
        "education_learning.csv",
        "education_social_welfare.csv"
    ]
    
    dataframes = []
    
    for file in education_files:
        try:
            df = pd.read_csv(base_path + file, encoding='utf-8')
            print(f"✓ Loaded {file}: {len(df)} records")
            
            # Standardize column mapping
            column_map = {
                'scheme_name': 'Name',
                'details': 'Description',
                'benefits': 'Benefit',
                'eligibility': 'Eligibility',
                'application': 'Application_Process',
                'documents': 'Documents',
                'level': 'Level',
                'schemeCategory': 'Category',
                'tags': 'Tags'
            }
            
            df = normalize_columns(df, column_map)
            
            # Add source information
            df['Source'] = file.replace('.csv', '')
            df['Type'] = 'Educational'
            df['State'] = 'All India'  # Most central schemes
            
            dataframes.append(df)
            
        except Exception as e:
            print(f"✗ Error loading {file}: {e}")
    
    return dataframes

def load_maharashtra_dataset():
    """Load Maharashtra-specific scholarships"""
    try:
        df = pd.read_csv("Maharashtra_Scholarships_Dataset.csv", encoding='utf-8')
        print(f"✓ Loaded Maharashtra Dataset: {len(df)} records")
        
        # Standardize columns
        column_map = {
            'Scholarship / Scheme Name': 'Name',
            'Provider / Department': 'Provider',
            'Caste / Category Eligibility': 'Category',
            'Education Level': 'Qualification',
            'Annual Family Income Limit': 'Income',
            'Benefit / Amount': 'Benefit',
            'Application Portal': 'Application_Link',
            'Key Notes': 'Description'
        }
        
        df = normalize_columns(df, column_map)
        df['Source'] = 'Maharashtra_Scholarships'
        df['Type'] = 'Government'
        df['State'] = 'Maharashtra'
        
        return df
        
    except Exception as e:
        print(f"✗ Error loading Maharashtra dataset: {e}")
        return None

def load_scholors_dataset():
    """Load Scholors.csv dataset"""
    try:
        df = pd.read_csv("Scholors.csv", encoding='utf-8')
        print(f"✓ Loaded Scholors Dataset: {len(df)} records")
        
        # Standardize columns
        column_map = {
            'LINKS': 'Application_Link'
        }
        
        df = normalize_columns(df, column_map)
        df['Source'] = 'Scholors'
        
        # Use existing State and Type columns
        if 'State' not in df.columns:
            df['State'] = 'All India'
        
        return df
        
    except Exception as e:
        print(f"✗ Error loading Scholors dataset: {e}")
        return None

def create_master_columns(dfs):
    """Create a unified schema for all datasets"""
    master_columns = [
        'ID',
        'Name',
        'Description',
        'Category',
        'State',
        'Qualification',
        'Income',
        'Benefit',
        'Eligibility',
        'Application_Process',
        'Application_Link',
        'Documents',
        'Level',
        'Type',
        'Provider',
        'Tags',
        'Source'
    ]
    
    standardized_dfs = []
    
    for df in dfs:
        # Create a new dataframe with master columns
        new_df = pd.DataFrame(columns=master_columns)
        
        # Copy existing columns
        for col in master_columns:
            if col in df.columns:
                new_df[col] = df[col]
            else:
                new_df[col] = ""
        
        standardized_dfs.append(new_df)
    
    return standardized_dfs

def remove_duplicates(df):
    """Remove duplicate scholarships based on name similarity"""
    print(f"\n📊 Records before deduplication: {len(df)}")
    
    # Clean names for comparison
    df['Name_Clean'] = df['Name'].apply(lambda x: clean_text(x).lower())
    
    # Remove exact duplicates
    df_unique = df.drop_duplicates(subset=['Name_Clean'], keep='first')
    
    print(f"📊 Records after removing exact duplicates: {len(df_unique)}")
    
    # Remove the temporary column
    df_unique = df_unique.drop('Name_Clean', axis=1)
    
    return df_unique

def add_features(df):
    """Add additional features for ML model"""
    # Extract income as numeric value
    def extract_income(income_str):
        if pd.isna(income_str) or income_str == "":
            return 0
        try:
            # Extract numeric value from strings like "≤ ₹2,50,000" or "800000"
            income_str = str(income_str).replace('₹', '').replace(',', '').replace('≤', '').replace('>', '').strip()
            # Extract first number found
            import re
            numbers = re.findall(r'\d+', income_str)
            if numbers:
                return int(numbers[0])
        except:
            pass
        return 0
    
    df['Income_Numeric'] = df['Income'].apply(extract_income)
    
    # Create category flags
    categories = ['SC', 'ST', 'OBC', 'EBC', 'VJNT', 'SBC', 'Minority', 'all', 'open']
    for cat in categories:
        df[f'Category_{cat}'] = df['Category'].apply(
            lambda x: 1 if cat.lower() in str(x).lower() else 0
        )
    
    # Education level flags
    education_levels = ['SSC', 'HSC', 'FYJC', 'Graduation', 'Post-graduation', 'Professional', 'Medical', 'Engineering']
    for level in education_levels:
        df[f'Level_{level}'] = df['Qualification'].apply(
            lambda x: 1 if level.lower() in str(x).lower() else 0
        )
    
    # State-specific flag
    df['Maharashtra_Specific'] = df['State'].apply(lambda x: 1 if 'Maharashtra' in str(x) else 0)
    
    return df

def main():
    print("=" * 70)
    print("🎓 SCHOLARSHIP MASTER DATASET BUILDER")
    print("=" * 70)
    print()
    
    # Load all datasets
    print("📂 Loading datasets...")
    print("-" * 70)
    
    all_dfs = []
    
    # Load education datasets from separated_datasets folder
    education_dfs = load_education_datasets()
    all_dfs.extend(education_dfs)
    
    # Load Maharashtra dataset
    mh_df = load_maharashtra_dataset()
    if mh_df is not None:
        all_dfs.append(mh_df)
    
    # Load Scholors dataset
    scholors_df = load_scholors_dataset()
    if scholors_df is not None:
        all_dfs.append(scholors_df)
    
    print()
    print("=" * 70)
    print(f"📊 Total datasets loaded: {len(all_dfs)}")
    print("=" * 70)
    print()
    
    # Standardize all dataframes
    print("🔄 Standardizing columns...")
    standardized_dfs = create_master_columns(all_dfs)
    
    # Combine all datasets
    print("🔗 Combining datasets...")
    master_df = pd.concat(standardized_dfs, ignore_index=True)
    print(f"✓ Combined dataset created: {len(master_df)} records")
    
    # Remove duplicates
    print("\n🧹 Removing duplicates...")
    master_df = remove_duplicates(master_df)
    
    # Add ID column
    master_df['ID'] = range(1, len(master_df) + 1)
    
    # Add ML features
    print("\n⚙️ Adding ML features...")
    master_df = add_features(master_df)
    
    # Clean and fill missing values
    print("🧼 Cleaning data...")
    for col in master_df.columns:
        if master_df[col].dtype == 'object':
            master_df[col] = master_df[col].fillna("").apply(clean_text)
    
    # Save master dataset
    output_file = "master_scholarships_dataset.csv"
    master_df.to_csv(output_file, index=False, encoding='utf-8')
    
    print()
    print("=" * 70)
    print("✅ MASTER DATASET CREATED SUCCESSFULLY!")
    print("=" * 70)
    print(f"📄 File: {output_file}")
    print(f"📊 Total Unique Scholarships: {len(master_df)}")
    print(f"📋 Total Columns: {len(master_df.columns)}")
    print()
    
    # Display statistics
    print("📈 DATASET STATISTICS:")
    print("-" * 70)
    print(f"  • Government Scholarships: {len(master_df[master_df['Type'].str.contains('Government|State|Central', case=False)])}")
    print(f"  • Private Scholarships: {len(master_df[master_df['Type'].str.contains('Private', case=False)])}")
    print(f"  • Maharashtra-specific: {master_df['Maharashtra_Specific'].sum()}")
    print(f"  • All India: {len(master_df) - master_df['Maharashtra_Specific'].sum()}")
    print()
    
    # Display source distribution
    print("📚 SOURCE DISTRIBUTION:")
    print("-" * 70)
    source_counts = master_df['Source'].value_counts()
    for source, count in source_counts.items():
        print(f"  • {source}: {count} scholarships")
    print()
    print("=" * 70)
    
    return master_df

if __name__ == "__main__":
    master_dataset = main()
    print("🎉 Dataset building complete! Ready for ML model training.")
