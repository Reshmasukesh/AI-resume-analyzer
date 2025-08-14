# Flask AI Resume Analyzer

A sophisticated Flask-based web application that analyzes resumes against job descriptions using AI and machine learning techniques. The app provides instant match scores, skill analysis, and beautiful visualizations with animated backgrounds.

## 🌟 Features

### Core Functionality
- **Resume Upload**: Support for PDF and DOCX file formats (up to 16MB)
- **Text Extraction**: Advanced text extraction from both PDF and DOCX files
- **AI-Powered Analysis**: Uses NLP techniques and machine learning for accurate matching
- **Match Score Calculation**: TF-IDF vectorization with cosine similarity analysis
- **Skill Extraction**: Automatic keyword and skill extraction from job descriptions

### User Interface
- **Minimalist Design**: Clean, responsive design with Tailwind CSS
- **Animated Backgrounds**: Cinematic Vanta.js effects (waves, fog, particles)
- **Interactive Charts**: Animated Chart.js doughnut charts showing match scores
- **Animated Counters**: Smooth counting animations that sync with chart animations
- **Responsive Layout**: Works perfectly on desktop and mobile devices

### Visualization & Analytics
- **Real-time Score Display**: Animated percentage counter
- **Skill Breakdown**: Visual categorization of matched vs missing skills
- **Progress Bars**: Animated skill coverage indicators
- **Color-coded Results**: Intuitive color schemes for different score ranges
- **Detailed Recommendations**: Actionable advice for improving match scores

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Installation

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

## 📁 Project Structure

```
flask-ai-resume-analyzer/
│
├── app.py                  # Flask backend application
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
│
├── templates/
│   ├── index.html         # Upload form page
│   └── result.html        # Results display page
│
├── static/
│   └── style.css          # Custom CSS and animations
│
└── uploads/               # Temporary file storage (auto-created)
```

## 💻 Usage

### Step 1: Upload Resume
- Navigate to the homepage
- Click "Choose File" and select your resume (PDF or DOCX)
- Supported formats: PDF, DOCX (maximum 16MB)

### Step 2: Paste Job Description
- Copy the complete job description from the job posting
- Paste it into the text area
- Include requirements, skills, and qualifications for best results

### Step 3: Analyze
- Click "Analyze Resume" button
- Wait for the AI processing to complete (usually 2-5 seconds)

### Step 4: Review Results
- View your match score with animated chart
- Review matched and missing skills
- Read personalized recommendations
- Use insights to improve your resume

## 🔧 Technical Details

### Backend Technologies
- **Flask**: Lightweight web framework
- **PyPDF2**: PDF text extraction
- **python-docx**: DOCX text processing
- **NLTK**: Natural language processing
- **scikit-learn**: Machine learning algorithms
- **Werkzeug**: Secure file handling

### Frontend Technologies
- **Tailwind CSS**: Utility-first CSS framework
- **Chart.js**: Interactive charts and animations
- **Vanta.js**: 3D animated backgrounds
- **Three.js**: 3D graphics library (dependency for Vanta.js)

### AI/ML Components
- **TF-IDF Vectorization**: Text feature extraction
- **Cosine Similarity**: Document similarity measurement
- **Part-of-Speech Tagging**: Skill identification
- **Keyword Extraction**: Relevant term identification
- **Text Preprocessing**: Cleaning and normalization

## 🎨 Customization

### Changing Background Effects
Edit the Vanta.js configuration in the HTML templates:

```javascript
// In index.html - Waves effect
VANTA.WAVES({
    el: "#vanta-bg",
    color: 0x2563eb,        // Blue color
    waveHeight: 15.00,
    waveSpeed: 0.75
});

// In result.html - Fog effect  
VANTA.FOG({
    el: "#vanta-bg",
    highlightColor: 0x3b82f6,
    baseColor: 0x0f172a
});
```

### Modifying Chart Colors
Update the Chart.js configuration in `result.html`:

```javascript
// Chart color scheme based on score
if (matchScore >= 80) {
    scoreColor = '#10b981'; // green
} else if (matchScore >= 60) {
    scoreColor = '#f59e0b'; // yellow
}
// ... more color conditions
```

### Adjusting Animation Timings
Modify CSS animations in `static/style.css`:

```css
.animate-fade-in {
    animation: fadeIn 0.8s ease-out forwards;
}

.animate-skill-pop {
    animation: skillPop 0.5s ease-out forwards;
}
```

## 🔒 Security Features

- **File Type Validation**: Only allows PDF and DOCX files
- **File Size Limits**: Maximum 16MB upload size
- **Secure Filename Handling**: Uses Werkzeug's secure_filename
- **Temporary File Cleanup**: Automatically removes uploaded files after processing
- **Input Sanitization**: Cleans and validates all user inputs

## 📊 Analysis Methodology

### Text Extraction
1. **PDF Files**: Uses PyPDF2 to extract text from all pages
2. **DOCX Files**: Extracts text from paragraphs and tables using python-docx
3. **Text Cleaning**: Removes special characters, normalizes whitespace

### Skill Identification
1. **POS Tagging**: Identifies nouns and adjectives as potential skills
2. **Pattern Matching**: Uses regex to find technology terms
3. **Stopword Filtering**: Removes common non-skill words
4. **Frequency Analysis**: Ranks skills by occurrence

### Scoring Algorithm
1. **TF-IDF Vectorization**: Converts text to numerical features
2. **Cosine Similarity**: Measures document similarity (0-1)
3. **Direct Matching**: Counts exact skill matches
4. **Weighted Combination**: Combines similarity and match scores
5. **Normalization**: Scales final score to 0-100%

## 🎯 Score Interpretation

- **80-100%**: Excellent match - Strong alignment with job requirements
- **60-79%**: Good match - Most requirements met, minor gaps
- **40-59%**: Fair match - Some alignment, significant improvements needed
- **0-39%**: Poor match - Major skill gaps, extensive improvements required

## 🚀 Performance Optimization

### Frontend Optimizations
- **Lazy Loading**: Animations start after page load
- **Reduced Motion**: Respects user accessibility preferences
- **Efficient Animations**: Uses CSS transforms and GPU acceleration
- **Responsive Images**: Optimized for different screen sizes

### Backend Optimizations
- **Text Caching**: Preprocessed text reduces computation
- **Efficient Algorithms**: Optimized NLP and ML operations
- **Memory Management**: Automatic cleanup of temporary files
- **Error Handling**: Graceful failure recovery

## 🔧 Troubleshooting

### Common Issues

**Issue**: "No module named 'nltk'"
```bash
pip install nltk
```

**Issue**: "NLTK data not found"
```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('averaged_perceptron_tagger')
```

**Issue**: PDF text extraction fails
- Ensure PDF contains selectable text (not scanned images)
- Try converting PDF to DOCX format
- Check if PDF is password protected

**Issue**: Low match scores for good resumes
- Ensure job description is complete and detailed
- Use keywords and terminology from the job posting
- Include relevant skills and technologies in your resume

### Performance Issues

**Slow processing times**:
- Reduce file size (compress PDF/DOCX)
- Simplify job description (remove irrelevant content)
- Check system resources (CPU/memory usage)

**Memory errors**:
- Reduce file size
- Restart the application
- Check available system memory

## 📝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

### Development Setup
```bash
# Install development dependencies
pip install -r requirements.txt

# Run in debug mode
export FLASK_ENV=development
python app.py
```

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Review the code comments for implementation details
3. Test with different file formats and job descriptions
4. Ensure all dependencies are properly installed

## 🎉 Acknowledgments

- **Flask** team for the excellent web framework
- **Chart.js** for beautiful chart animations
- **Vanta.js** for stunning 3D backgrounds
- **NLTK** team for comprehensive NLP tools
- **scikit-learn** for machine learning algorithms
- **Tailwind CSS** for rapid UI development

---

**Built with ❤️ and AI for better job matching!**
