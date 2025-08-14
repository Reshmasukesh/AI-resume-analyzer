#!/usr/bin/env python3
"""
Demo script to showcase the AI Resume Analyzer capabilities
This script demonstrates the text analysis without the web interface
"""

import re
import string
from collections import Counter

# Sample data for demonstration
SAMPLE_RESUME = """
John Doe
Software Developer

EXPERIENCE:
Senior Python Developer at TechCorp (2020-2023)
• Developed web applications using Flask and Django frameworks
• Implemented RESTful APIs and microservices architecture
• Worked with MySQL and PostgreSQL databases
• Used Git for version control and collaborated with Agile teams
• Deployed applications on AWS EC2 and managed Docker containers

Junior Developer at StartupXYZ (2018-2020)
• Built responsive web interfaces using HTML, CSS, JavaScript, and React
• Integrated third-party APIs and payment systems
• Performed unit testing and debugging
• Participated in code reviews and sprint planning

SKILLS:
Programming Languages: Python, JavaScript, Java, SQL
Frameworks: Flask, Django, React, Node.js, Express
Databases: MySQL, PostgreSQL, MongoDB, Redis
Tools: Git, Docker, Jenkins, AWS, Linux
"""

SAMPLE_JOB_DESCRIPTION = """
Senior Full Stack Developer

We are seeking a talented Senior Full Stack Developer to join our dynamic team. 

Requirements:
• 3+ years of experience in Python web development
• Strong knowledge of Flask or Django frameworks
• Experience with JavaScript and modern frontend frameworks (React, Vue, or Angular)
• Proficiency in SQL and database design (MySQL, PostgreSQL)
• Familiarity with cloud platforms (AWS, Azure, or GCP)
• Experience with version control systems (Git)
• Knowledge of containerization technologies (Docker)
• Understanding of Agile development methodologies
• Experience with API development and integration
• Knowledge of testing frameworks and best practices

Preferred Qualifications:
• Experience with microservices architecture
• Knowledge of CI/CD pipelines
• Familiarity with NoSQL databases (MongoDB, Redis)
• Experience with serverless technologies
• Understanding of DevOps practices
"""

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
    """Extract skills and keywords from job description using simple NLP"""

    # Common stop words to exclude
    stop_words = {
        'experience', 'required', 'preferred', 'must', 'should', 'will', 'can', 'able',
        'work', 'working', 'team', 'skills', 'knowledge', 'understanding', 'ability',
        'strong', 'good', 'excellent', 'years', 'year', 'minimum', 'maximum', 'plus',
        'include', 'including', 'such', 'well', 'also', 'may', 'would', 'could',
        'job', 'role', 'position', 'candidate', 'applicant', 'seeking', 'looking',
        'the', 'and', 'or', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'
    }

    # Preprocess text
    clean_text = preprocess_text(job_description)

    # Split into words
    words = clean_text.split()

    # Filter words (length > 2, not in stop words, alphabetic)
    filtered_words = [
        word for word in words 
        if len(word) > 2 and word not in stop_words and word.isalpha()
    ]

    # Technology patterns (common tech skills)
    tech_patterns = [
        'python', 'java', 'javascript', 'sql', 'html', 'css',
        'react', 'angular', 'vue', 'flask', 'django', 'node',
        'mysql', 'postgresql', 'mongodb', 'redis',
        'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'git',
        'linux', 'api', 'rest', 'microservices', 'agile', 'scrum'
    ]

    # Find tech skills in the text
    tech_skills = [skill for skill in tech_patterns if skill in clean_text]

    # Combine and count all potential skills
    all_words = filtered_words + tech_skills
    word_counts = Counter(all_words)

    # Return top skills
    top_skills = [word for word, count in word_counts.most_common(15)]

    return top_skills

def calculate_simple_match_score(resume_text, job_skills):
    """Calculate a simple match score between resume and job skills"""
    if not job_skills:
        return 0, [], []

    # Preprocess resume text
    clean_resume = preprocess_text(resume_text)

    # Check which skills are present
    matched_skills = []
    missing_skills = []

    for skill in job_skills:
        if skill.lower() in clean_resume:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    # Calculate score
    if job_skills:
        score = (len(matched_skills) / len(job_skills)) * 100
    else:
        score = 0

    return round(score, 1), matched_skills, missing_skills

def print_separator(title):
    """Print a nice separator with title"""
    print("\n" + "="*60)
    print(f" {title} ".center(60))
    print("="*60)

def print_skills_list(skills, title, color_code=""):
    """Print a formatted list of skills"""
    print(f"\n{color_code}{title}:")
    if skills:
        for i, skill in enumerate(skills, 1):
            print(f"  {i:2d}. {skill}")
    else:
        print("  (None)")
    print("\033[0m")  # Reset color

def main():
    """Main demo function"""
    print("🤖 AI Resume Analyzer - Demo Script")
    print("This script demonstrates the text analysis capabilities")

    print_separator("SAMPLE RESUME")
    print(SAMPLE_RESUME)

    print_separator("SAMPLE JOB DESCRIPTION")
    print(SAMPLE_JOB_DESCRIPTION)

    print_separator("ANALYSIS PROCESS")

    print("\n1. Extracting skills from job description...")
    job_skills = extract_skills_and_keywords(SAMPLE_JOB_DESCRIPTION)

    print("\n2. Calculating match score...")
    match_score, matched_skills, missing_skills = calculate_simple_match_score(
        SAMPLE_RESUME, job_skills
    )

    print_separator("RESULTS")

    # Display match score with color coding
    print(f"\n🎯 MATCH SCORE: {match_score}%")

    if match_score >= 80:
        print("\033[92m🎉 Excellent match! This resume strongly aligns with the job requirements.\033[0m")
    elif match_score >= 60:
        print("\033[93m👍 Good match! Most requirements are met with minor gaps.\033[0m")
    elif match_score >= 40:
        print("\033[91m⚠️ Fair match. Some improvements needed.\033[0m")
    else:
        print("\033[91m📈 Significant improvements needed.\033[0m")

    # Display skills analysis
    print_skills_list(matched_skills, "✅ MATCHED SKILLS", "\033[92m")
    print_skills_list(missing_skills, "❌ MISSING SKILLS", "\033[91m")

    # Display statistics
    print_separator("STATISTICS")
    print(f"Total Skills Identified: {len(job_skills)}")
    print(f"Skills Matched: {len(matched_skills)}")
    print(f"Skills Missing: {len(missing_skills)}")
    print(f"Match Percentage: {match_score}%")

    # Recommendations
    print_separator("RECOMMENDATIONS")
    print("\n💡 To improve your match score:")

    if missing_skills:
        print("\n🔹 Add these missing skills to your resume (if you have experience):")
        for skill in missing_skills[:5]:  # Show top 5 missing skills
            print(f"   • {skill}")

    print("\n🔹 General tips:")
    print("   • Use keywords from the job description")
    print("   • Quantify your achievements with metrics")
    print("   • Include relevant projects and certifications")
    print("   • Tailor your resume for each application")

    print("\n" + "="*60)
    print(" Demo completed! ".center(60))
    print("="*60)

if __name__ == "__main__":
    main()
