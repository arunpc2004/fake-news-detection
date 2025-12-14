# 🔍 Fake News Detection

NLP-based machine learning model to detect fake news with Streamlit UI for real-time analysis.

## Features

- **Real-time Analysis**: Instant fake news detection
- **Modern UI**: Clean, responsive Streamlit interface
- **Confidence Scoring**: Prediction confidence levels
- **Detailed Metrics**: Sentiment, readability, and bias analysis
- **Sample Articles**: Test with pre-loaded examples
- **Interactive Charts**: Visual feature importance

## Tech Stack

- **Python**: Core programming language
- **Streamlit**: Web UI framework
- **Scikit-learn**: Machine learning library
- **TF-IDF**: Text vectorization
- **Logistic Regression**: Classification algorithm
- **Plotly**: Interactive visualizations

## Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Application**
   ```bash
   streamlit run app.py
   ```

3. **Open Browser**
   - Navigate to `http://localhost:8501`
   - Enter news article text
   - Click "Analyze" for results

## Model Performance

- **Algorithm**: TF-IDF + Logistic Regression
- **Features**: Text vectorization, N-grams
- **Accuracy**: ~94% (on sample data)

## Usage

1. Paste news article text in the input area
2. Click "🔍 Analyze" button
3. View prediction results and confidence score
4. Check detailed analysis metrics
5. Explore key features chart

## Sample Testing

Use the built-in sample articles to test the model:
- **Real News**: Factual, well-structured articles
- **Fake News**: Sensationalized, clickbait content

## Project Structure

```
fake-news-detection/
├── app.py              # Main Streamlit application
├── model.py            # ML model and preprocessing
├── requirements.txt    # Python dependencies
└── README.md          # Project documentation
```

## Future Enhancements

- Larger training dataset
- Deep learning models (BERT, RoBERTa)
- Source credibility analysis
- Multi-language support
- API endpoints