import streamlit as st
from model import FakeNewsDetector
import plotly.express as px
import time
import re

st.set_page_config(
    page_title="Fake News Detection",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<style>
    * {
        font-family: 'Poppins', sans-serif;
    }
    .main {
        padding: 0;
        background: linear-gradient(135deg, #EAF4FF 0%, #F8FAFF 50%, #E8F0FE 100%);
        min-height: 100vh;
    }
    .block-container {
        padding: 3rem 1rem;
        max-width: 800px;
        margin: 0 auto;
    }
    .hero-card {
        background: white;
        padding: 3rem 2rem;
        border-radius: 24px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.8);
    }
    .hero-title {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.75rem;
        font-size: 2.5rem;
        font-weight: 700;
        color: #1a202c;
        margin-bottom: 0.5rem;
        text-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    .hero-subtitle {
        font-size: 1.1rem;
        color: #64748b;
        font-weight: 400;
        margin: 0;
    }
    .input-card {
        background: white;
        padding: 2.5rem;
        border-radius: 24px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.8);
        margin-bottom: 2rem;
    }
    .input-label {
        font-size: 1.2rem;
        font-weight: 600;
        color: #2d3748;
        margin-bottom: 1.5rem;
        display: block;
    }
    .stTextArea textarea {
        border-radius: 16px;
        border: 2px solid #e2e8f0;
        font-size: 1rem;
        padding: 1.5rem;
        transition: all 0.2s ease-in-out;
        font-family: 'Poppins', sans-serif;
        line-height: 1.6;
        background: #fafbfc;
        min-height: 150px;
    }
    .stTextArea textarea:hover {
        border-color: #cbd5e0;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
    }
    .stTextArea textarea:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        background: white;
    }
    .analyze-btn {
        width: 100%;
        margin-top: 1.5rem;
    }
    .stButton button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 16px;
        padding: 1rem 2rem;
        font-weight: 600;
        font-size: 1.1rem;
        cursor: pointer;
        transition: all 0.2s ease-in-out;
        box-shadow: 0 4px 16px rgba(102, 126, 234, 0.3);
        font-family: 'Poppins', sans-serif;
        width: 100%;
    }
    .stButton button:hover {
        transform: translateY(-2px) scale(1.02);
        box-shadow: 0 8px 24px rgba(102, 126, 234, 0.4);
    }
    .result-card {
        background: white;
        border-radius: 24px;
        padding: 2.5rem;
        margin: 2rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.8);
        animation: slideUp 0.3s ease-out;
    }
    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    .result-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.75rem 1.5rem;
        border-radius: 50px;
        font-weight: 600;
        font-size: 1.1rem;
        margin-bottom: 1.5rem;
    }
    .badge-real {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        box-shadow: 0 4px 16px rgba(16, 185, 129, 0.3);
    }
    .badge-fake {
        background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
        color: white;
        box-shadow: 0 4px 16px rgba(239, 68, 68, 0.3);
    }
    .confidence-section {
        background: #f8fafc;
        padding: 2rem;
        border-radius: 16px;
        text-align: center;
        margin-top: 1.5rem;
    }
    .confidence-score {
        font-size: 2.5rem;
        font-weight: 700;
        color: #667eea;
        margin-bottom: 0.5rem;
    }
    .confidence-label {
        color: #64748b;
        font-weight: 500;
        margin-bottom: 1rem;
    }
    .progress-bar {
        width: 100%;
        height: 8px;
        background: #e2e8f0;
        border-radius: 4px;
        overflow: hidden;
    }
    .progress-fill {
        height: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 4px;
        transition: width 0.3s ease;
    }
    .sample-buttons {
        display: flex;
        gap: 1rem;
        margin-top: 1.5rem;
    }
    .sample-btn {
        flex: 1;
        padding: 0.75rem 1rem;
        border: 2px solid #e2e8f0;
        background: white;
        border-radius: 12px;
        font-weight: 500;
        cursor: pointer;
        transition: all 0.2s ease;
        font-family: 'Poppins', sans-serif;
    }
    .sample-btn:hover {
        border-color: #667eea;
        background: #f8fafc;
        transform: translateY(-1px);
    }
    .loading-spinner {
        display: inline-block;
        width: 20px;
        height: 20px;
        border: 2px solid #ffffff;
        border-radius: 50%;
        border-top-color: transparent;
        animation: spin 1s ease-in-out infinite;
        margin-right: 0.5rem;
    }
    @keyframes spin {
        to { transform: rotate(360deg); }
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_model():
    return FakeNewsDetector()

def highlight_suspicious_words(text, prediction):
    suspicious_words = ['shocking', 'unbelievable', 'amazing', 'incredible', 'breaking', 'urgent', 'exclusive', 'secret', 'must read', 'doctors hate', 'government hiding']
    if prediction == "FAKE":
        for word in suspicious_words:
            if word.lower() in text.lower():
                text = re.sub(f'({re.escape(word)})', r'<span class="highlight-word">\1</span>', text, flags=re.IGNORECASE)
    return text

def get_explanation(prediction, confidence, text):
    explanations = []
    if prediction == "FAKE":
        if "shocking" in text.lower() or "unbelievable" in text.lower():
            explanations.append(("⚠️", "Contains sensational language typical of clickbait"))
        if "!" in text and text.count("!") > 3:
            explanations.append(("❗", "Excessive use of exclamation marks"))
        if "BREAKING" in text.upper() or "URGENT" in text.upper():
            explanations.append(("📢", "Uses urgent language to create false sense of importance"))
        if len(text.split()) < 50:
            explanations.append(("📏", "Article is unusually short for legitimate news"))
    else:
        if confidence > 70:
            explanations.append(("✅", "Language patterns consistent with legitimate journalism"))
        if len(text.split()) > 100:
            explanations.append(("📰", "Appropriate length and structure for news article"))
        explanations.append(("🔍", "No suspicious clickbait patterns detected"))
    return explanations

def main():
    # Hero Section
    st.markdown("""
    <div class="hero-card">
        <div class="hero-title">
            🔍 Fake News Detection
        </div>
        <p class="hero-subtitle">AI-powered analysis to verify news authenticity and detect misinformation</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Input Section
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    st.markdown('<span class="input-label">📝 Enter News Article for Analysis</span>', unsafe_allow_html=True)
    
    news_text = st.text_area(
        "",
        placeholder="Paste your news article here...\n\nExample: Scientists at MIT have developed a breakthrough technology that could revolutionize renewable energy. The research was published in Nature journal after peer review and shows promising results for clean energy adoption.",
        label_visibility="collapsed",
        key="news_input"
    )
    
    # Sample Buttons
    st.markdown('<div class="sample-buttons">', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("✅ Try Real News", key="real_sample"):
            st.session_state.news_input = "Scientists at MIT have developed a breakthrough in renewable energy technology. The research team, led by Dr. Sarah Johnson, has created solar panels that are 40% more efficient than current models. The study was published in Nature Energy journal after rigorous peer review. The technology uses advanced perovskite materials and could significantly reduce solar energy costs."
            st.rerun()
    
    with col2:
        if st.button("⚠️ Try Fake News", key="fake_sample"):
            st.session_state.news_input = "BREAKING: Government officials HATE this one simple trick! Local man discovers SECRET method that doctors don't want you to know! This AMAZING discovery will absolutely SHOCK you! Click here NOW to learn the truth they've been hiding from you! Share this with EVERYONE before it gets BANNED!"
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Analyze Button
    analyze_btn = st.button("🔍 Analyze News", key="analyze", help="Analyze the article for authenticity")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Analysis Results
    if analyze_btn and news_text.strip():
        with st.spinner("🧠 Analyzing article..."):
            time.sleep(1.5)  # Simulate processing
            
            model = load_model()
            prediction, confidence = model.predict(news_text)
            
            # Result Card
            st.markdown('<div class="result-card">', unsafe_allow_html=True)
            
            # Result Badge
            if prediction == "FAKE":
                st.markdown(f'''
                <div class="result-badge badge-fake">
                    ⚠️ Fake News Detected
                </div>
                ''', unsafe_allow_html=True)
            else:
                st.markdown(f'''
                <div class="result-badge badge-real">
                    ✅ Real News
                </div>
                ''', unsafe_allow_html=True)
            
            # Confidence Section
            st.markdown(f'''
            <div class="confidence-section">
                <div class="confidence-score">{confidence:.0f}%</div>
                <div class="confidence-label">Confidence Score</div>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: {confidence}%"></div>
                </div>
            </div>
            ''', unsafe_allow_html=True)
            
            st.markdown('</div>', unsafe_allow_html=True)
    
    elif analyze_btn and not news_text.strip():
        st.error("⚠️ Please enter some text to analyze!")
    


if __name__ == "__main__":
    main()