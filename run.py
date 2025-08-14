#!/usr/bin/env python3
"""
Simple script to run the Flask AI Resume Analyzer
"""

import subprocess
import sys
import os

def check_dependencies():
    """Check if required packages are installed"""
    try:
        import flask
        import PyPDF2
        import docx
        import nltk
        import sklearn
        print("✅ All dependencies found!")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def download_nltk_data():
    """Download required NLTK data"""
    try:
        import nltk
        nltk.download('punkt', quiet=True)
        nltk.download('stopwords', quiet=True)
        nltk.download('averaged_perceptron_tagger', quiet=True)
        print("✅ NLTK data downloaded!")
    except Exception as e:
        print(f"⚠️ Warning: Could not download NLTK data: {e}")

if __name__ == "__main__":
    print("🚀 Starting Flask AI Resume Analyzer...")

    if not check_dependencies():
        sys.exit(1)

    download_nltk_data()

    print("🌐 Starting server at http://localhost:5000")
    print("📝 Press Ctrl+C to stop the server")

    # Import and run the Flask app
    from app import app
    app.run(debug=True, host='0.0.0.0', port=5000)
