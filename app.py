import os
import re
import string
from flask import Flask, request, render_template, redirect, url_for, flash, jsonify
from werkzeug.utils import secure_filename
from werkzeug.exceptions import RequestEntityTooLarge
import PyPDF2
import docx
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from collections import Counter

# Initialize Flask app
app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf', 'docx'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Download required NLTK data (run once)
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('corpora/stopwords')
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('punkt')
    nltk.download('stopwords')
    nltk.download('averaged_perceptron_tagger')

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.tag import pos_tag

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_pdf(file_path):
    """Extract text from PDF file using PyPDF2"""
    try:
        text = ""
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
        return text
    except Exception as e:
        print(f"Error extracting PDF text: {e}")
        return ""

def extract_text_from_docx(file_path):
    """Extract text from DOCX file using python-docx"""
    try:
        doc = docx.Document(file_path)
        text = ""

        # Extract text from paragraphs
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"

        # Extract text from tables
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    text += cell.text + " "
            text += "\n"

        return text
    except Exception as e:
        print(f"Error extracting DOCX text: {e}")
        return ""

def preprocess_text(text):
    """Clean and preprocess text for analysis"""
    # Convert to lowercase
    text = text.lower()

    # Remove extra whitespace and newlines
    text = re.sub(r'\s+', ' ', text)

    # Remove special characters but keep alphanumeric and spaces
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    return text

def extract_skills_and_keywords(job_description):
    """Extract skills and keywords from job description using NLP"""
    # Preprocess text
    clean_text = preprocess_text(job_description)

    # Get English stopwords
    stop_words = set(stopwords.words('english'))

    # Add common non-skill words to stop words
    additional_stop_words = {
        'experience', 'required', 'preferred', 'must', 'should', 'will', 'can', 'able',
        'work', 'working', 'team', 'skills', 'knowledge', 'understanding', 'ability',
        'strong', 'good', 'excellent', 'years', 'year', 'minimum', 'maximum', 'plus',
        'include', 'including', 'such', 'well', 'also', 'may', 'would', 'could',
        'job', 'role', 'position', 'candidate', 'applicant', 'seeking', 'looking'
    }
    stop_words.update(additional_stop_words)

    # Tokenize and get POS tags
    tokens = word_tokenize(clean_text)
    pos_tags = pos_tag(tokens)

    # Extract nouns and adjectives (likely to be skills/technologies)
    skills_candidates = []
    for word, pos in pos_tags:
        if (pos in ['NN', 'NNS', 'NNP', 'NNPS', 'JJ'] and 
            word not in stop_words and 
            len(word) > 2 and
            word.isalpha()):
            skills_candidates.append(word)

    # Also extract common technology patterns (case-insensitive)
    tech_patterns = [
        r'\b(?:python|java|javascript|c\+\+|c#|php|ruby|go|rust|swift)\b',
        r'\b(?:react|angular|vue|node|express|django|flask|spring)\b',
        r'\b(?:sql|mysql|postgresql|mongodb|redis|elasticsearch)\b',
        r'\b(?:aws|azure|gcp|docker|kubernetes|jenkins|git)\b',
        r'\b(?:machine learning|deep learning|ai|data science|analytics)\b',
        r'\b(?:html|css|bootstrap|tailwind|sass|less)\b',
        r'\b(?:api|rest|graphql|microservices|devops|agile|scrum)\b'
    ]

    tech_skills = []
    for pattern in tech_patterns:
        matches = re.findall(pattern, job_description.lower())
        tech_skills.extend(matches)

    # Combine and get most frequent
    all_skills = skills_candidates + tech_skills
    skill_counts = Counter(all_skills)

    # Return top skills
    top_skills = [skill for skill, count in skill_counts.most_common(20)]

    return top_skills

def calculate_match_score(resume_text, job_skills):
    """Calculate match score between resume and job description"""
    if not job_skills:
        return 0, [], []

    # Preprocess resume text
    clean_resume = preprocess_text(resume_text)

    # Create documents for TF-IDF
    documents = [clean_resume, ' '.join(job_skills)]

    # Calculate TF-IDF vectors
    vectorizer = TfidfVectorizer(
        max_features=1000,
        stop_words='english',
        ngram_range=(1, 2)
    )

    try:
        tfidf_matrix = vectorizer.fit_transform(documents)

        # Calculate cosine similarity
        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
        base_score = similarity[0][0] * 100

        # Also check direct skill matches
        matched_skills = []
        missing_skills = []

        for skill in job_skills:
            if skill.lower() in clean_resume:
                matched_skills.append(skill)
            else:
                missing_skills.append(skill)

        # Calculate skill-based score
        if job_skills:
            skill_match_ratio = len(matched_skills) / len(job_skills)
            skill_score = skill_match_ratio * 100
        else:
            skill_score = 0

        # Combine scores (weighted average)
        final_score = (base_score * 0.6) + (skill_score * 0.4)
        final_score = min(final_score, 100)  # Cap at 100%

        return round(final_score, 1), matched_skills, missing_skills

    except Exception as e:
        print(f"Error calculating match score: {e}")
        # Fallback to simple word matching
        matched_skills = []
        missing_skills = []

        for skill in job_skills:
            if skill.lower() in clean_resume:
                matched_skills.append(skill)
            else:
                missing_skills.append(skill)

        if job_skills:
            score = (len(matched_skills) / len(job_skills)) * 100
        else:
            score = 0

        return round(score, 1), matched_skills, missing_skills

@app.errorhandler(RequestEntityTooLarge)
def handle_file_too_large(e):
    """Handle file size too large error"""
    flash('File is too large. Maximum size is 16MB.', 'error')
    return redirect(url_for('index'))

@app.route('/')
def index():
    """Render upload form"""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze_resume():
    """Process uploaded resume and job description"""
    # Check if file is present
    if 'resume' not in request.files:
        flash('No resume file uploaded', 'error')
        return redirect(url_for('index'))

    file = request.files['resume']
    job_description = request.form.get('job_description', '').strip()

    # Validate inputs
    if file.filename == '':
        flash('No resume file selected', 'error')
        return redirect(url_for('index'))

    if not job_description:
        flash('Job description is required', 'error')
        return redirect(url_for('index'))

    if not allowed_file(file.filename):
        flash('Invalid file type. Please upload PDF or DOCX files only.', 'error')
        return redirect(url_for('index'))

    try:
        # Save uploaded file
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)

        # Extract text based on file type
        file_ext = filename.rsplit('.', 1)[1].lower()

        if file_ext == 'pdf':
            resume_text = extract_text_from_pdf(file_path)
        elif file_ext == 'docx':
            resume_text = extract_text_from_docx(file_path)
        else:
            flash('Unsupported file format', 'error')
            return redirect(url_for('index'))

        # Clean up uploaded file
        os.remove(file_path)

        if not resume_text.strip():
            flash('Could not extract text from the uploaded file. Please ensure the file contains readable text.', 'error')
            return redirect(url_for('index'))

        # Extract skills from job description
        job_skills = extract_skills_and_keywords(job_description)

        # Calculate match score
        match_score, matched_skills, missing_skills = calculate_match_score(resume_text, job_skills)

        # Prepare results
        results = {
            'filename': filename,
            'match_score': match_score,
            'matched_skills': matched_skills,
            'missing_skills': missing_skills,
            'total_skills': len(job_skills)
        }

        return render_template('result.html', **results)

    except Exception as e:
        # Clean up file if it exists
        if 'file_path' in locals() and os.path.exists(file_path):
            os.remove(file_path)

        flash(f'An error occurred while processing your request: {str(e)}', 'error')
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
