#!/usr/bin/env python3
"""
Data Download and Setup Script for Fraud Detection RAG System

This script helps you download and set up the required dataset for the fraud detection system.
"""

import os
import zipfile
import requests
from pathlib import Path

def create_directories():
    """Create necessary directories for the project"""
    directories = ['data', 'models', 'logs']
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}/")

def download_creditcard_data():
    """
    Instructions for downloading the Credit Card Fraud Detection dataset
    
    The dataset is available on Kaggle and requires manual download:
    1. Go to: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud
    2. Click 'Download' (requires Kaggle account)
    3. Extract the zip file
    4. Place 'creditcard.csv' in the 'data/' directory
    """
    print("📥 Credit Card Fraud Detection Dataset")
    print("=" * 50)
    print("This dataset requires manual download from Kaggle:")
    print("1. Visit: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud")
    print("2. Sign in to Kaggle (free account)")
    print("3. Click 'Download'")
    print("4. Extract the zip file")
    print("5. Place 'creditcard.csv' in the 'data/' directory")
    print()
    print("Expected file location: data/creditcard.csv")
    print("File size: ~145MB")
    print()

def create_sample_data():
    """Create a small sample dataset for testing (if main dataset not available)"""
    import pandas as pd
    import numpy as np
    
    print("🧪 Creating sample dataset for testing...")
    
    # Create sample data
    np.random.seed(42)
    n_samples = 1000
    
    sample_data = pd.DataFrame({
        'Time': np.random.randint(0, 172800, n_samples),  # 48 hours in seconds
        'V1': np.random.normal(0, 1, n_samples),
        'V2': np.random.normal(0, 1, n_samples),
        'V3': np.random.normal(0, 1, n_samples),
        'V4': np.random.normal(0, 1, n_samples),
        'V5': np.random.normal(0, 1, n_samples),
        'Amount': np.random.exponential(100, n_samples),
        'Class': np.random.choice([0, 1], n_samples, p=[0.998, 0.002])  # 0.2% fraud rate
    })
    
    # Save sample data
    sample_data.to_csv('data/sample_creditcard.csv', index=False)
    print("✅ Created sample dataset: data/sample_creditcard.csv")
    print("⚠️  This is for testing only - use real dataset for production")

def check_data_files():
    """Check if required data files exist"""
    print("🔍 Checking data files...")
    
    data_files = {
        'data/creditcard.csv': 'Main dataset (145MB)',
        'data/sample_creditcard.csv': 'Sample dataset (for testing)'
    }
    
    for file_path, description in data_files.items():
        if os.path.exists(file_path):
            size_mb = os.path.getsize(file_path) / (1024 * 1024)
            print(f"✅ {file_path} ({size_mb:.1f}MB) - {description}")
        else:
            print(f"❌ {file_path} - {description} (MISSING)")
    
    print()

def main():
    """Main setup function"""
    print("🚀 Fraud Detection RAG System - Data Setup")
    print("=" * 50)
    
    # Create directories
    create_directories()
    print()
    
    # Check existing data
    check_data_files()
    
    # Provide download instructions
    download_creditcard_data()
    
    # Create sample data if no main dataset
    if not os.path.exists('data/creditcard.csv'):
        print("📝 No main dataset found. Creating sample data for testing...")
        create_sample_data()
        print()
        print("💡 To use the full system:")
        print("   1. Download the real dataset from Kaggle")
        print("   2. Place 'creditcard.csv' in 'data/' directory")
        print("   3. Restart the notebook")
    
    print("✅ Setup complete!")
    print("\n📚 Next steps:")
    print("   1. Add your Google Gemini API key to the notebook")
    print("   2. Open fraud_detection_rag_system_llm.ipynb")
    print("   3. Run the cells in order")

if __name__ == "__main__":
    main()
