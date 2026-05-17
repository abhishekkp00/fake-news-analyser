#!/usr/bin/env python3
"""
Quick test to verify the Fake News Detection application setup
"""

import os
import sys

def test_setup():
    print("=" * 60)
    print("🔍 Fake News Detection - Setup Verification")
    print("=" * 60)
    
    # Check model artifacts
    print("\n1. Checking model artifacts...")
    model_dir = '/home/abhishek/Projects/fake-news/model_artifacts'
    
    if not os.path.exists(model_dir):
        print("   ❌ Model artifacts directory not found!")
        return False
    
    files_to_check = ['fake_news_model.pkl', 'metadata.pkl', 'model_info.txt']
    all_exist = True
    for file in files_to_check:
        file_path = os.path.join(model_dir, file)
        if os.path.exists(file_path):
            size = os.path.getsize(file_path)
            print(f"   ✓ {file} ({size:,} bytes)")
        else:
            print(f"   ❌ {file} not found!")
            all_exist = False
    
    if not all_exist:
        return False
    
    # Check dataset
    print("\n2. Checking dataset...")
    dataset_path = '/home/abhishek/Projects/fake-news/FakeNewsNet.csv'
    if os.path.exists(dataset_path):
        size = os.path.getsize(dataset_path)
        print(f"   ✓ FakeNewsNet.csv ({size:,} bytes)")
    else:
        print("   ❌ Dataset not found!")
        return False
    
    # Check application files
    print("\n3. Checking application files...")
    app_files = ['app.py', 'requirements.txt', 'README.md', 'fake_news.ipynb']
    for file in app_files:
        file_path = os.path.join('/home/abhishek/Projects/fake-news', file)
        if os.path.exists(file_path):
            size = os.path.getsize(file_path)
            print(f"   ✓ {file} ({size:,} bytes)")
        else:
            print(f"   ❌ {file} not found!")
            return False
    
    # Test imports
    print("\n4. Testing Python imports...")
    try:
        import streamlit
        print("   ✓ streamlit")
    except ImportError:
        print("   ❌ streamlit not installed")
        return False
    
    try:
        import joblib
        print("   ✓ joblib")
    except ImportError:
        print("   ❌ joblib not installed")
        return False
    
    try:
        import sklearn
        print("   ✓ scikit-learn")
    except ImportError:
        print("   ❌ scikit-learn not installed")
        return False
    
    try:
        import pandas
        print("   ✓ pandas")
    except ImportError:
        print("   ❌ pandas not installed")
        return False
    
    # Test loading model
    print("\n5. Testing model loading...")
    try:
        import joblib
        model_path = os.path.join(model_dir, 'fake_news_model.pkl')
        model = joblib.load(model_path)
        metadata = joblib.load(os.path.join(model_dir, 'metadata.pkl'))
        print(f"   ✓ Model loaded successfully")
        print(f"   ✓ Model type: {metadata['model_name']}")
        print(f"   ✓ Test Accuracy: {metadata['test_accuracy']:.4f}")
    except Exception as e:
        print(f"   ❌ Error loading model: {e}")
        return False
    
    # Test prediction
    print("\n6. Testing model prediction...")
    try:
        import re
        def clean_text(text):
            text = str(text).lower()
            text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
            text = re.sub(r'\S+@\S+', '', text)
            text = re.sub(r'[^a-zA-Z\s]', '', text)
            text = re.sub(r'\s+', ' ', text).strip()
            return text
        
        test_text = "Breaking news: stock market reaches record high"
        cleaned = clean_text(test_text)
        prediction = model.predict([cleaned])[0]
        probabilities = model.predict_proba([cleaned])[0]
        label = "REAL" if prediction == 1 else "FAKE"
        confidence = max(probabilities) * 100
        
        print(f"   ✓ Test text: '{test_text}'")
        print(f"   ✓ Prediction: {label} ({confidence:.2f}% confidence)")
    except Exception as e:
        print(f"   ❌ Error making prediction: {e}")
        return False
    
    print("\n" + "=" * 60)
    print("✅ All checks passed! Setup is complete and working.")
    print("=" * 60)
    print("\n🚀 To run the application, use:")
    print("   python -m streamlit run app.py")
    print("\n📊 To view training notebook:")
    print("   jupyter notebook fake_news.ipynb")
    return True

if __name__ == "__main__":
    success = test_setup()
    sys.exit(0 if success else 1)
