#!/usr/bin/env python3
"""
Test script to verify that all dependencies are properly installed
and the core functionality works correctly.
"""

import sys
import importlib

def test_import(module_name, description):
    """Test if a module can be imported"""
    try:
        importlib.import_module(module_name)
        print(f"✅ {description}")
        return True
    except ImportError as e:
        print(f"❌ {description} - Error: {e}")
        return False

def test_flask_app():
    """Test if the Flask app can be imported and basic routes work"""
    try:
        from app import app
        print("✅ Flask app imports successfully")

        # Test if routes are registered
        with app.test_client() as client:
            response = client.get('/')
            if response.status_code == 200:
                print("✅ Index route working")
            else:
                print(f"⚠️ Index route returned status {response.status_code}")

        return True
    except Exception as e:
        print(f"❌ Flask app test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing Flask AI Resume Analyzer Installation")
    print("=" * 50)

    all_passed = True

    # Test core dependencies
    tests = [
        ("flask", "Flask web framework"),
        ("PyPDF2", "PDF processing"),
        ("docx", "DOCX processing (python-docx)"),
        ("nltk", "Natural Language Toolkit"),
        ("sklearn", "scikit-learn machine learning"),
        ("numpy", "NumPy numerical computing"),
        ("werkzeug", "Werkzeug utilities"),
    ]

    for module, description in tests:
        if not test_import(module, description):
            all_passed = False

    print("\n" + "=" * 50)

    # Test NLTK data
    try:
        import nltk
        nltk.data.find('tokenizers/punkt')
        nltk.data.find('corpora/stopwords')
        nltk.data.find('taggers/averaged_perceptron_tagger')
        print("✅ NLTK data available")
    except LookupError:
        print("⚠️ NLTK data missing - will be downloaded on first run")

    # Test Flask app
    if not test_flask_app():
        all_passed = False

    print("\n" + "=" * 50)

    if all_passed:
        print("🎉 All tests passed! Your installation is ready.")
        print("\n🚀 You can now run the application with:")
        print("   python app.py")
        print("\n📚 Or run the demo script:")
        print("   python demo.py")
    else:
        print("❌ Some tests failed. Please check the installation.")
        print("\n🔧 Try running:")
        print("   pip install -r requirements.txt")

    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
