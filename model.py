import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import pickle
import os

class FakeNewsDetector:
    def __init__(self):
        self.model = self._create_model()
        self.vectorizer = TfidfVectorizer(
            max_features=5000,
            stop_words='english',
            ngram_range=(1, 2),
            lowercase=True
        )
        self._train_model()
    
    def _create_model(self):
        """Create the ML pipeline"""
        return Pipeline([
            ('tfidf', TfidfVectorizer(
                max_features=5000,
                stop_words='english',
                ngram_range=(1, 2),
                lowercase=True
            )),
            ('classifier', LogisticRegression(random_state=42))
        ])
    
    def _train_model(self):
        """Train with sample data (in real scenario, use large dataset)"""
        # Sample training data
        fake_samples = [
            "BREAKING: You won't believe this shocking discovery! Doctors hate this trick!",
            "URGENT: Government hiding the truth! Share before it's deleted!",
            "AMAZING: This one simple trick will change your life forever!",
            "SHOCKING: Celebrity reveals secret that will blow your mind!",
            "EXCLUSIVE: Insider reveals what they don't want you to know!",
            "MUST READ: This will make you question everything you know!",
            "VIRAL: Everyone is talking about this incredible breakthrough!",
            "EXPOSED: The truth behind the conspiracy they've been hiding!"
        ]
        
        real_samples = [
            "The Federal Reserve announced a 0.25% interest rate increase following their monthly meeting.",
            "Researchers at Stanford University published findings on climate change in Nature journal.",
            "The stock market closed higher today with technology shares leading gains.",
            "Local authorities reported a decrease in crime rates for the third consecutive quarter.",
            "Scientists have discovered a new species of marine life in the Pacific Ocean.",
            "The city council approved the budget for infrastructure improvements next year.",
            "Medical researchers completed phase 2 trials for the new treatment protocol.",
            "Economic indicators suggest steady growth in the manufacturing sector."
        ]
        
        # Combine samples
        X = fake_samples + real_samples
        y = ['FAKE'] * len(fake_samples) + ['REAL'] * len(real_samples)
        
        # Train the model
        self.model.fit(X, y)
    
    def preprocess_text(self, text):
        """Clean and preprocess text"""
        # Remove special characters and digits
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        # Convert to lowercase
        text = text.lower()
        # Remove extra whitespace
        text = ' '.join(text.split())
        return text
    
    def predict(self, text):
        """Predict if news is fake or real"""
        cleaned_text = self.preprocess_text(text)
        prediction = self.model.predict([cleaned_text])[0]
        
        # Get prediction probabilities
        probabilities = self.model.predict_proba([cleaned_text])[0]
        confidence = max(probabilities) * 100
        
        return prediction, confidence
    
    def get_sentiment_score(self, text):
        """Simple sentiment analysis based on keywords"""
        positive_words = ['good', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic']
        negative_words = ['bad', 'terrible', 'awful', 'horrible', 'shocking', 'devastating']
        
        text_lower = text.lower()
        pos_count = sum(1 for word in positive_words if word in text_lower)
        neg_count = sum(1 for word in negative_words if word in text_lower)
        
        total_words = len(text.split())
        sentiment = (pos_count - neg_count) / max(total_words, 1)
        return sentiment
    
    def get_readability_score(self, text):
        """Simple readability score based on sentence and word length"""
        sentences = text.split('.')
        words = text.split()
        
        if len(sentences) == 0 or len(words) == 0:
            return 0
        
        avg_sentence_length = len(words) / len(sentences)
        avg_word_length = sum(len(word) for word in words) / len(words)
        
        # Simple readability formula
        readability = 206.835 - (1.015 * avg_sentence_length) - (84.6 * avg_word_length / 4.7)
        return max(0, min(100, readability))
    
    def get_bias_score(self, text):
        """Detect potential bias indicators"""
        bias_indicators = [
            'shocking', 'unbelievable', 'amazing', 'incredible', 'must read',
            'breaking', 'urgent', 'exclusive', 'secret', 'hidden truth',
            'they don\'t want you to know', 'doctors hate', 'government hiding'
        ]
        
        text_lower = text.lower()
        bias_count = sum(1 for indicator in bias_indicators if indicator in text_lower)
        total_words = len(text.split())
        
        bias_score = (bias_count / max(total_words, 1)) * 100
        return min(bias_score, 1.0)
    
    def get_key_features(self, text):
        """Get key features that influenced the prediction"""
        # Get TF-IDF features
        tfidf_matrix = self.model.named_steps['tfidf'].transform([text])
        feature_names = self.model.named_steps['tfidf'].get_feature_names_out()
        
        # Get coefficients from logistic regression
        coefficients = self.model.named_steps['classifier'].coef_[0]
        
        # Get top features
        tfidf_scores = tfidf_matrix.toarray()[0]
        feature_importance = tfidf_scores * coefficients
        
        # Get top 5 features
        top_indices = np.argsort(np.abs(feature_importance))[-5:]
        
        features = {}
        for idx in top_indices:
            if tfidf_scores[idx] > 0:
                features[feature_names[idx]] = abs(feature_importance[idx])
        
        return dict(sorted(features.items(), key=lambda x: x[1], reverse=True))