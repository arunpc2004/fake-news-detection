// Sample news articles
const realNewsExample = `Scientists at MIT have developed a breakthrough in renewable energy technology. The research team, led by Dr. Sarah Johnson, has created solar panels that are 40% more efficient than current models. The study was published in Nature Energy journal after rigorous peer review. The technology uses advanced perovskite materials and could significantly reduce solar energy costs while accelerating the global transition to clean energy sources. The research was funded by the Department of Energy and involved collaboration with multiple universities.`;

const fakeNewsExample = `BREAKING: Government officials HATE this one simple trick! Local man discovers SECRET method that doctors don't want you to know! This AMAZING discovery will absolutely SHOCK you! Click here NOW to learn the truth they've been hiding from you! Share this with EVERYONE before it gets BANNED! You won't believe what happens next! This will change your life FOREVER!`;

// Current mode
let currentMode = 'text';
let analysisHistory = [];

// Load sample news functions
function loadRealNews() {
    document.getElementById('newsInput').value = realNewsExample;
    updateStats();
    animateTextarea();
}

function loadFakeNews() {
    document.getElementById('newsInput').value = fakeNewsExample;
    updateStats();
    animateTextarea();
}

// Clear input
function clearInput() {
    document.getElementById('newsInput').value = '';
    updateStats();
}

// Set mode (text or URL)
function setMode(mode) {
    currentMode = mode;
    
    // Update active feature card
    document.querySelectorAll('.feature-card').forEach(card => {
        card.classList.remove('active');
    });
    
    if (mode === 'text') {
        document.querySelector('.feature-card').classList.add('active');
        document.getElementById('textMode').style.display = 'block';
        document.getElementById('urlMode').style.display = 'none';
    } else if (mode === 'url') {
        document.querySelectorAll('.feature-card')[1].classList.add('active');
        document.getElementById('textMode').style.display = 'none';
        document.getElementById('urlMode').style.display = 'block';
    }
    
    hideHistory();
}

// Show history
function showHistory() {
    document.querySelectorAll('.feature-card').forEach(card => {
        card.classList.remove('active');
    });
    document.querySelectorAll('.feature-card')[2].classList.add('active');
    
    document.getElementById('textMode').style.display = 'none';
    document.getElementById('urlMode').style.display = 'none';
    document.getElementById('historySection').style.display = 'block';
    
    displayHistory();
}

function hideHistory() {
    document.getElementById('historySection').style.display = 'none';
}

// Update character and word count
function updateStats() {
    const text = document.getElementById('newsInput').value;
    const charCount = text.length;
    const wordCount = text.trim() ? text.trim().split(/\s+/).length : 0;
    
    document.getElementById('charCount').textContent = charCount;
    document.getElementById('wordCount').textContent = wordCount;
}

// Animate textarea when content is loaded
function animateTextarea() {
    const textarea = document.getElementById('newsInput');
    textarea.style.transform = 'scale(1.02)';
    textarea.style.borderColor = '#4F46E5';
    
    setTimeout(() => {
        textarea.style.transform = 'scale(1)';
        textarea.style.borderColor = 'transparent';
    }, 300);
}

// Enhanced fake news detection algorithm
function detectFakeNews(text) {
    const suspiciousWords = [
        'shocking', 'unbelievable', 'amazing', 'incredible', 'breaking', 
        'urgent', 'exclusive', 'secret', 'must read', 'doctors hate', 
        'government hiding', 'click here', 'share this', 'banned', 
        'won\'t believe', 'simple trick', 'one weird trick', 'miracle',
        'exposed', 'revealed', 'conspiracy', 'cover-up'
    ];
    
    const clickbaitPhrases = [
        'you won\'t believe', 'this will shock you', 'doctors hate', 
        'government officials hate', 'click here now', 'share before',
        'they don\'t want you to know', 'will blow your mind'
    ];
    
    const textLower = text.toLowerCase();
    let suspiciousScore = 0;
    let totalWords = text.split(' ').length;
    
    // Check for suspicious words
    suspiciousWords.forEach(word => {
        if (textLower.includes(word)) {
            suspiciousScore += 2;
        }
    });
    
    // Check for clickbait phrases
    clickbaitPhrases.forEach(phrase => {
        if (textLower.includes(phrase)) {
            suspiciousScore += 5;
        }
    });
    
    // Check for excessive punctuation
    const exclamationCount = (text.match(/!/g) || []).length;
    if (exclamationCount > 3) {
        suspiciousScore += exclamationCount;
    }
    
    // Check for all caps words
    const capsWords = text.match(/\b[A-Z]{3,}\b/g) || [];
    suspiciousScore += capsWords.length * 2;
    
    // Check article length
    if (totalWords < 50) {
        suspiciousScore += 3;
    } else if (totalWords > 500) {
        suspiciousScore -= 2; // Longer articles are typically more credible
    }
    
    // Check for credible sources
    const credibleSources = ['reuters', 'bbc', 'cnn', 'nytimes', 'washingtonpost', 'nature', 'science'];
    const hasCredibleSource = credibleSources.some(source => textLower.includes(source));
    if (hasCredibleSource) {
        suspiciousScore -= 5;
    }
    
    // Calculate final score
    const maxPossibleScore = 50;
    const fakeScore = Math.min((suspiciousScore / maxPossibleScore) * 100, 95);
    const realScore = 100 - fakeScore;
    
    // Determine if fake or real
    const isFake = fakeScore > 50;
    const confidence = isFake ? fakeScore : realScore;
    
    return {
        prediction: isFake ? 'FAKE' : 'REAL',
        confidence: Math.round(confidence),
        suspiciousScore: suspiciousScore,
        explanation: generateExplanation(isFake, suspiciousScore, textLower, totalWords)
    };
}

// Generate AI explanation
function generateExplanation(isFake, suspiciousScore, textLower, wordCount) {
    let explanation = [];
    
    if (isFake) {
        explanation.push("🚨 This article shows multiple characteristics of misinformation:");
        
        if (textLower.includes('shocking') || textLower.includes('unbelievable')) {
            explanation.push("• Uses sensational language designed to provoke emotional responses");
        }
        if (textLower.includes('click here') || textLower.includes('share this')) {
            explanation.push("• Contains typical clickbait call-to-action phrases");
        }
        if ((textLower.match(/!/g) || []).length > 3) {
            explanation.push("• Excessive use of exclamation marks indicates emotional manipulation");
        }
        if (wordCount < 50) {
            explanation.push("• Article is unusually short for legitimate journalism");
        }
        if (textLower.includes('secret') || textLower.includes('they don\'t want you to know')) {
            explanation.push("• Appeals to conspiracy theories and hidden knowledge");
        }
    } else {
        explanation.push("✅ This article appears to be legitimate news based on:");
        
        if (wordCount > 100) {
            explanation.push("• Appropriate length and structure for professional journalism");
        }
        if (textLower.includes('study') || textLower.includes('research') || textLower.includes('published')) {
            explanation.push("• References to scientific studies or research");
        }
        if (textLower.includes('university') || textLower.includes('journal')) {
            explanation.push("• Mentions credible academic institutions or publications");
        }
        explanation.push("• Language patterns consistent with factual reporting");
        explanation.push("• No suspicious clickbait or emotional manipulation detected");
    }
    
    return explanation.join('\n');
}

// Analyze news function
async function analyzeNews() {
    const newsText = document.getElementById('newsInput').value.trim();
    
    if (!newsText) {
        alert('⚠️ Please enter some text to analyze!');
        return;
    }
    
    // Show loading state
    const btnText = document.getElementById('btnText');
    const spinner = document.getElementById('spinner');
    const analyzeBtn = document.querySelector('.analyze-btn.primary');
    
    btnText.style.display = 'none';
    spinner.style.display = 'block';
    analyzeBtn.disabled = true;
    analyzeBtn.style.cursor = 'not-allowed';
    
    // Simulate API call delay
    await new Promise(resolve => setTimeout(resolve, 2500));
    
    // Perform analysis
    const result = detectFakeNews(newsText);
    
    // Add to history
    analysisHistory.unshift({
        text: newsText.substring(0, 100) + '...',
        result: result.prediction,
        confidence: result.confidence,
        timestamp: new Date().toLocaleString()
    });
    
    // Keep only last 10 analyses
    if (analysisHistory.length > 10) {
        analysisHistory = analysisHistory.slice(0, 10);
    }
    
    // Hide loading state
    btnText.style.display = 'block';
    spinner.style.display = 'none';
    analyzeBtn.disabled = false;
    analyzeBtn.style.cursor = 'pointer';
    
    // Show results
    showResults(result);
}

// Analyze URL function
async function analyzeURL() {
    const url = document.getElementById('urlInput').value.trim();
    
    if (!url) {
        alert('⚠️ Please enter a URL to analyze!');
        return;
    }
    
    // Simulate URL analysis
    alert('🔗 URL analysis feature coming soon! This would fetch and analyze the article content from the provided URL.');
}

// Show results function
function showResults(result) {
    const resultCard = document.getElementById('resultCard');
    const resultBadge = document.getElementById('resultBadge');
    const confidenceScore = document.getElementById('confidenceScore');
    const progressCircle = document.getElementById('progressCircle');
    const explanationText = document.getElementById('explanationText');
    const credibilityScore = document.getElementById('credibilityScore');
    
    // Set badge content and style
    if (result.prediction === 'FAKE') {
        resultBadge.textContent = '⚠️ Fake News Detected';
        resultBadge.className = 'result-badge badge-fake';
    } else {
        resultBadge.textContent = '✅ Real News';
        resultBadge.className = 'result-badge badge-real';
    }
    
    // Set confidence score
    confidenceScore.textContent = `${result.confidence}%`;
    
    // Set explanation
    explanationText.textContent = result.explanation;
    
    // Calculate credibility score
    const credibility = result.prediction === 'REAL' ? 
        Math.min(85 + (result.confidence - 50) / 5, 95) : 
        Math.max(15 + (50 - result.confidence) / 5, 5);
    credibilityScore.textContent = `${Math.round(credibility)}%`;
    
    // Update new features
    updateFeatureValues(result);
    
    // Show result card with animation
    resultCard.style.display = 'block';
    
    // Animate progress circle
    const circumference = 2 * Math.PI * 50;
    const offset = circumference - (result.confidence / 100) * circumference;
    
    setTimeout(() => {
        progressCircle.style.strokeDashoffset = offset;
    }, 100);
    
    // Scroll to results
    resultCard.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

// Update feature values
function updateFeatureValues(result) {
    const sentimentValue = document.getElementById('sentimentValue');
    const biasValue = document.getElementById('biasValue');
    const readabilityValue = document.getElementById('readabilityValue');
    const factCheckValue = document.getElementById('factCheckValue');
    
    // Sentiment Analysis
    const sentiment = result.prediction === 'FAKE' ? 'Negative' : 'Neutral';
    sentimentValue.textContent = sentiment;
    
    // Bias Detection
    const bias = result.confidence > 80 ? 'Low' : result.confidence > 60 ? 'Medium' : 'High';
    biasValue.textContent = bias;
    
    // Readability
    const readability = result.confidence > 70 ? 'Good' : 'Poor';
    readabilityValue.textContent = readability;
    
    // Fact Check
    const factCheck = result.prediction === 'REAL' ? 'Verified' : 'Disputed';
    factCheckValue.textContent = factCheck;
}

// New action functions
function shareResult() {
    if (navigator.share) {
        navigator.share({
            title: 'Fake News Detection Result',
            text: 'Check out this news analysis result!',
            url: window.location.href
        });
    } else {
        // Fallback for browsers that don't support Web Share API
        const url = window.location.href;
        navigator.clipboard.writeText(url).then(() => {
            alert('Result link copied to clipboard!');
        });
    }
}

function downloadReport() {
    const reportData = {
        timestamp: new Date().toISOString(),
        analysis: 'Fake News Detection Report',
        result: document.getElementById('resultBadge').textContent,
        confidence: document.getElementById('confidenceScore').textContent,
        credibility: document.getElementById('credibilityScore').textContent
    };
    
    const blob = new Blob([JSON.stringify(reportData, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'fake-news-analysis-report.json';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}

function saveToHistory() {
    const currentAnalysis = {
        text: document.getElementById('newsInput').value.substring(0, 100) + '...',
        result: document.getElementById('resultBadge').textContent.includes('Real') ? 'REAL' : 'FAKE',
        confidence: parseInt(document.getElementById('confidenceScore').textContent),
        timestamp: new Date().toLocaleString()
    };
    
    analysisHistory.unshift(currentAnalysis);
    if (analysisHistory.length > 10) {
        analysisHistory = analysisHistory.slice(0, 10);
    }
    
    alert('Analysis saved to history!');
}

// Display history
function displayHistory() {
    const historyList = document.getElementById('historyList');
    
    if (analysisHistory.length === 0) {
        historyList.innerHTML = '<div class="history-item">No analysis history yet. Start by analyzing some news articles!</div>';
        return;
    }
    
    historyList.innerHTML = analysisHistory.map(item => `
        <div class="history-item">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
                <span style="font-weight: 600; color: ${item.result === 'REAL' ? '#10B981' : '#EF4444'};">
                    ${item.result === 'REAL' ? '✅' : '⚠️'} ${item.result}
                </span>
                <span style="font-size: 0.9rem; opacity: 0.7;">${item.confidence}% confidence</span>
            </div>
            <div style="font-size: 0.9rem; opacity: 0.8; margin-bottom: 0.5rem;">${item.text}</div>
            <div style="font-size: 0.8rem; opacity: 0.6;">${item.timestamp}</div>
        </div>
    `).join('');
}

// Theme toggle
function toggleTheme() {
    const body = document.body;
    const themeIcon = document.getElementById('themeIcon');
    
    if (body.getAttribute('data-theme') === 'dark') {
        body.removeAttribute('data-theme');
        themeIcon.textContent = '🌙';
    } else {
        body.setAttribute('data-theme', 'dark');
        themeIcon.textContent = '☀️';
    }
}

// Event listeners
document.addEventListener('DOMContentLoaded', function() {
    // Update stats on input
    const newsInput = document.getElementById('newsInput');
    newsInput.addEventListener('input', updateStats);
    
    // Add enter key support for textarea
    newsInput.addEventListener('keydown', function(event) {
        if (event.ctrlKey && event.key === 'Enter') {
            analyzeNews();
        }
    });
    
    // Add hover effects to cards
    const cards = document.querySelectorAll('.hero-card, .input-card, .feature-card');
    
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            if (!this.classList.contains('feature-card')) {
                this.style.transform = 'translateY(-3px)';
            }
        });
        
        card.addEventListener('mouseleave', function() {
            if (!this.classList.contains('feature-card')) {
                this.style.transform = 'translateY(0)';
            }
        });
    });
    
    // Initialize stats
    updateStats();
    
    // Add keyboard shortcuts
    document.addEventListener('keydown', function(event) {
        if (event.ctrlKey && event.key === 's') {
            event.preventDefault();
            saveToHistory();
        }
        if (event.ctrlKey && event.key === 'd') {
            event.preventDefault();
            downloadReport();
        }
    });
});