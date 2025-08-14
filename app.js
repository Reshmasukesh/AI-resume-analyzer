// Application data from provided JSON
const appData = {
  sample_skills: {
    tech_skills: ["Python", "JavaScript", "React", "Flask", "Django", "SQL", "MongoDB", "AWS", "Docker", "Git", "HTML", "CSS", "Node.js", "PostgreSQL", "Redis", "Kubernetes", "Jenkins", "API", "Microservices", "Agile"],
    business_skills: ["Project Management", "Team Leadership", "Problem Solving", "Communication", "Analytics", "Strategy", "Planning", "Collaboration", "Innovation", "Adaptability"]
  },
  sample_job_descriptions: [
    {
      title: "Senior Full Stack Developer",
      skills: ["Python", "JavaScript", "React", "Flask", "SQL", "AWS", "Git", "Docker", "API", "Agile"],
      description: "We are seeking a Senior Full Stack Developer with expertise in Python, JavaScript, React, and Flask. Experience with SQL databases, AWS cloud services, and containerization with Docker is required."
    },
    {
      title: "Data Scientist", 
      skills: ["Python", "SQL", "Analytics", "MongoDB", "AWS", "Problem Solving", "Communication", "Innovation"],
      description: "Looking for a Data Scientist skilled in Python, SQL, and analytics. Experience with NoSQL databases like MongoDB and cloud platforms like AWS is preferred."
    }
  ],
  ui_colors: {
    primary: "#3b82f6",
    secondary: "#8b5cf6", 
    success: "#10b981",
    danger: "#ef4444",
    warning: "#f59e0b"
  },
  animations: {
    chart_duration: 2000,
    counter_duration: 2000,
    skill_tag_delay: 100,
    loading_duration: 3000
  }
};

// Global variables
let vantaWaves = null;
let vantaFog = null;
let matchChart = null;

// DOM Elements
const uploadPage = document.getElementById('upload-page');
const resultsPage = document.getElementById('results-page');
const uploadForm = document.getElementById('upload-form');
const resumeFile = document.getElementById('resume-file');
const jobDescription = document.getElementById('job-description');
const btnText = document.getElementById('btn-text');
const loadingSpinner = document.getElementById('loading-spinner');
const analyzeAnotherBtn = document.getElementById('analyze-another');
const fileUploadContainer = document.querySelector('.file-upload-container');
const fileText = document.querySelector('.file-text');

// Initialize application
document.addEventListener('DOMContentLoaded', function() {
    initializeVantaWaves();
    setupEventListeners();
    setupFileUpload();
});

// Initialize Vanta.js waves background
function initializeVantaWaves() {
    if (typeof VANTA !== 'undefined' && VANTA.WAVES) {
        vantaWaves = VANTA.WAVES({
            el: "#vanta-waves",
            mouseControls: true,
            touchControls: true,
            gyroControls: false,
            minHeight: 200.00,
            minWidth: 200.00,
            scale: 1.00,
            scaleMobile: 1.00,
            color: 0x3b82f6,
            shininess: 30.00,
            waveHeight: 15.00,
            waveSpeed: 1.00,
            zoom: 0.75
        });
    }
}

// Initialize Vanta.js fog background
function initializeVantaFog() {
    if (typeof VANTA !== 'undefined' && VANTA.FOG) {
        vantaFog = VANTA.FOG({
            el: "#vanta-fog",
            mouseControls: true,
            touchControls: true,
            gyroControls: false,
            minHeight: 200.00,
            minWidth: 200.00,
            highlightColor: 0x8b5cf6,
            midtoneColor: 0x3b82f6,
            lowlightColor: 0x1e40af,
            baseColor: 0x000000,
            blurFactor: 0.6,
            speed: 1.20,
            zoom: 1.00
        });
    }
}

// Setup event listeners
function setupEventListeners() {
    uploadForm.addEventListener('submit', handleFormSubmit);
    analyzeAnotherBtn.addEventListener('click', resetToUploadPage);
}

// Setup file upload functionality
function setupFileUpload() {
    resumeFile.addEventListener('change', function(e) {
        if (e.target.files.length > 0) {
            const fileName = e.target.files[0].name;
            fileText.textContent = fileName;
            fileUploadContainer.classList.add('has-file');
        } else {
            fileText.textContent = 'Click to upload or drag and drop';
            fileUploadContainer.classList.remove('has-file');
        }
    });

    // Drag and drop functionality
    fileUploadContainer.addEventListener('dragover', function(e) {
        e.preventDefault();
        this.style.borderColor = 'rgba(59, 130, 246, 0.6)';
        this.style.background = 'rgba(255, 255, 255, 0.1)';
    });

    fileUploadContainer.addEventListener('dragleave', function(e) {
        e.preventDefault();
        this.style.borderColor = 'rgba(255, 255, 255, 0.4)';
        this.style.background = 'rgba(255, 255, 255, 0.05)';
    });

    fileUploadContainer.addEventListener('drop', function(e) {
        e.preventDefault();
        this.style.borderColor = 'rgba(255, 255, 255, 0.4)';
        this.style.background = 'rgba(255, 255, 255, 0.05)';
        
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            resumeFile.files = files;
            const fileName = files[0].name;
            fileText.textContent = fileName;
            fileUploadContainer.classList.add('has-file');
        }
    });
}

// Handle form submission
async function handleFormSubmit(e) {
    e.preventDefault();
    
    // Show loading state
    btnText.classList.add('hidden');
    loadingSpinner.classList.remove('hidden');
    
    // Simulate AI analysis delay
    await new Promise(resolve => setTimeout(resolve, appData.animations.loading_duration));
    
    // Generate analysis results
    const results = generateAnalysisResults();
    
    // Switch to results page
    showResultsPage(results);
}

// Generate mock analysis results
function generateAnalysisResults() {
    const jobDescText = jobDescription.value.toLowerCase();
    const allSkills = [...appData.sample_skills.tech_skills, ...appData.sample_skills.business_skills];
    
    // Extract skills mentioned in job description
    const requiredSkills = allSkills.filter(skill => 
        jobDescText.includes(skill.toLowerCase())
    );
    
    // If no skills detected, use a sample job
    if (requiredSkills.length === 0) {
        const sampleJob = appData.sample_job_descriptions[Math.floor(Math.random() * appData.sample_job_descriptions.length)];
        requiredSkills.push(...sampleJob.skills);
    }
    
    // Simulate resume skills (randomly match 60-85% of required skills)
    const matchPercentage = Math.floor(Math.random() * 26) + 60; // 60-85%
    const numMatched = Math.floor((requiredSkills.length * matchPercentage) / 100);
    
    // Randomly select matched skills
    const shuffledRequired = [...requiredSkills].sort(() => 0.5 - Math.random());
    const matchedSkills = shuffledRequired.slice(0, numMatched);
    const missingSkills = shuffledRequired.slice(numMatched);
    
    // Add some additional skills from resume
    const additionalSkills = allSkills.filter(skill => !requiredSkills.includes(skill))
        .sort(() => 0.5 - Math.random())
        .slice(0, Math.floor(Math.random() * 5) + 3);
    
    return {
        matchPercentage,
        matchedSkills: [...matchedSkills, ...additionalSkills],
        missingSkills,
        recommendations: generateRecommendations(missingSkills, matchPercentage)
    };
}

// Generate recommendations based on analysis
function generateRecommendations(missingSkills, matchPercentage) {
    const recommendations = [];
    
    if (matchPercentage >= 80) {
        recommendations.push("Excellent match! Your resume aligns well with the job requirements. Consider highlighting your experience with the matched skills more prominently.");
    } else if (matchPercentage >= 60) {
        recommendations.push("Good foundation! Focus on developing the missing skills to increase your competitiveness for this role.");
    } else {
        recommendations.push("Consider gaining experience in the missing skills before applying, or look for entry-level positions that offer training in these areas.");
    }
    
    if (missingSkills.length > 0) {
        recommendations.push(`Priority skills to develop: ${missingSkills.slice(0, 3).join(', ')}. Consider taking online courses or working on projects that demonstrate these skills.`);
    }
    
    recommendations.push("Tailor your resume to include specific examples and metrics that showcase your proficiency in the matched skills.");
    
    if (missingSkills.some(skill => appData.sample_skills.tech_skills.includes(skill))) {
        recommendations.push("For technical skills, consider building a portfolio project that demonstrates your abilities and showcases your learning progress.");
    }
    
    return recommendations;
}

// Show results page with animations
function showResultsPage(results) {
    // Destroy waves animation
    if (vantaWaves) {
        vantaWaves.destroy();
        vantaWaves = null;
    }
    
    // Hide upload page and show results page
    uploadPage.classList.add('hidden');
    resultsPage.classList.remove('hidden');
    
    // Initialize fog background
    setTimeout(() => {
        initializeVantaFog();
    }, 100);
    
    // Animate results display
    setTimeout(() => {
        displayMatchScore(results.matchPercentage);
        displaySkills(results.matchedSkills, results.missingSkills);
        displayRecommendations(results.recommendations);
    }, 500);
}

// Display animated match score with chart
function displayMatchScore(percentage) {
    const ctx = document.getElementById('match-chart').getContext('2d');
    const matchPercentageEl = document.getElementById('match-percentage');
    
    // Create doughnut chart
    matchChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            datasets: [{
                data: [percentage, 100 - percentage],
                backgroundColor: [
                    appData.ui_colors.success,
                    'rgba(255, 255, 255, 0.1)'
                ],
                borderWidth: 0,
                cutout: '70%'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    enabled: false
                }
            },
            animation: {
                animateRotate: true,
                duration: appData.animations.chart_duration,
                easing: 'easeOutQuart'
            }
        }
    });
    
    // Animate percentage counter
    animateCounter(matchPercentageEl, 0, percentage, appData.animations.counter_duration);
}

// Animate counter from start to end value
function animateCounter(element, start, end, duration) {
    const startTime = performance.now();
    
    function updateCounter(currentTime) {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);
        
        // Easing function (ease-out-quart)
        const easeOut = 1 - Math.pow(1 - progress, 4);
        const current = Math.floor(start + (end - start) * easeOut);
        
        element.textContent = current + '%';
        
        if (progress < 1) {
            requestAnimationFrame(updateCounter);
        }
    }
    
    requestAnimationFrame(updateCounter);
}

// Display skills with staggered animations
function displaySkills(matchedSkills, missingSkills) {
    const matchedContainer = document.getElementById('matched-skills');
    const missingContainer = document.getElementById('missing-skills');
    
    // Clear containers
    matchedContainer.innerHTML = '';
    missingContainer.innerHTML = '';
    
    // Add matched skills with staggered animation
    matchedSkills.forEach((skill, index) => {
        setTimeout(() => {
            const tag = createSkillTag(skill, 'matched');
            matchedContainer.appendChild(tag);
        }, index * appData.animations.skill_tag_delay);
    });
    
    // Add missing skills with staggered animation
    missingSkills.forEach((skill, index) => {
        setTimeout(() => {
            const tag = createSkillTag(skill, 'missing');
            missingContainer.appendChild(tag);
        }, (matchedSkills.length + index) * appData.animations.skill_tag_delay);
    });
}

// Create skill tag element
function createSkillTag(skill, type) {
    const tag = document.createElement('span');
    tag.className = `skill-tag ${type}`;
    tag.textContent = skill;
    return tag;
}

// Display recommendations
function displayRecommendations(recommendations) {
    const container = document.getElementById('recommendations');
    container.innerHTML = '';
    
    recommendations.forEach((rec, index) => {
        setTimeout(() => {
            const p = document.createElement('p');
            p.textContent = rec;
            container.appendChild(p);
        }, index * 200);
    });
}

// Reset to upload page
function resetToUploadPage() {
    // Destroy fog animation
    if (vantaFog) {
        vantaFog.destroy();
        vantaFog = null;
    }
    
    // Destroy chart
    if (matchChart) {
        matchChart.destroy();
        matchChart = null;
    }
    
    // Hide results page and show upload page
    resultsPage.classList.add('hidden');
    uploadPage.classList.remove('hidden');
    
    // Reset form
    uploadForm.reset();
    btnText.classList.remove('hidden');
    loadingSpinner.classList.add('hidden');
    fileText.textContent = 'Click to upload or drag and drop';
    fileUploadContainer.classList.remove('has-file');
    
    // Reinitialize waves background
    setTimeout(() => {
        initializeVantaWaves();
    }, 100);
}

// Handle window resize for Vanta backgrounds
window.addEventListener('resize', function() {
    if (vantaWaves) {
        vantaWaves.resize();
    }
    if (vantaFog) {
        vantaFog.resize();
    }
});

// Cleanup on page unload
window.addEventListener('beforeunload', function() {
    if (vantaWaves) {
        vantaWaves.destroy();
    }
    if (vantaFog) {
        vantaFog.destroy();
    }
    if (matchChart) {
        matchChart.destroy();
    }
});