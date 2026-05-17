import streamlit as st
import joblib
import os
import re
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Fake News Detector",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling
st.markdown("""
    <style>
    .main {
        padding: 0rem 0rem;
    }
    .prediction-true {
        background-color: #d4edda;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #28a745;
    }
    .prediction-false {
        background-color: #f8d7da;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #dc3545;
    }
    .confidence-bar {
        height: 30px;
        border-radius: 5px;
        background-color: #e0e0e0;
        position: relative;
        overflow: hidden;
    }
    .confidence-fill {
        height: 100%;
        background: linear-gradient(90deg, #4CAF50, #45a049);
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# Load model and metadata
@st.cache_resource
def load_model():
    model_path = '/home/abhishek/Projects/fake-news/model_artifacts/fake_news_model.pkl'
    metadata_path = '/home/abhishek/Projects/fake-news/model_artifacts/metadata.pkl'
    
    if not os.path.exists(model_path):
        st.error("Model not found! Please run the training notebook first.")
        st.stop()
    
    model = joblib.load(model_path)
    metadata = joblib.load(metadata_path)
    return model, metadata

# Text cleaning function (same as in notebook)
def clean_text(text):
    if not text:
        return ""
    text = str(text).lower()
    # Remove URLs
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    # Remove email addresses
    text = re.sub(r'\S+@\S+', '', text)
    # Remove special characters and digits
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# Prediction function
def predict_news(model, text):
    cleaned_text = clean_text(text)
    
    if not cleaned_text:
        return None, None, None
    
    prediction = model.predict([cleaned_text])[0]
    probabilities = model.predict_proba([cleaned_text])[0]
    
    label = "REAL" if prediction == 1 else "FAKE"
    confidence = max(probabilities) * 100
    
    return label, confidence, probabilities


def set_example_text(example_text):
    st.session_state.news_title = example_text
    st.session_state.run_prediction = True

# Main application
def main():
    # Title
    st.markdown("# 📰 Fake News Detector")
    st.markdown("---")
    
    # Load model
    try:
        model, metadata = load_model()
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return
    
    # Sidebar with information
    with st.sidebar:
        st.markdown("## ℹ️ About This App")
        st.markdown("""
        This application uses **Machine Learning** to detect whether a news article 
        is fake or real based on its title.
        
        **Model Details:**
        - **Algorithm**: Multinomial Naive Bayes
        - **Accuracy**: 83.65%
        - **F1-Score**: 0.8968
        - **Features**: TF-IDF (max 5000 features, bigrams)
        """)
        
        st.markdown("---")
        st.markdown("## 📊 Model Performance")
        st.metric("Accuracy", "83.65%")
        st.metric("Precision", "85.38%")
        st.metric("Recall", "94.42%")
        st.metric("F1-Score", "0.8968")
        
        st.markdown("---")
        st.markdown("**How to use:**")
        st.markdown("""
        1. Enter a news title in the text box
        2. Click 'Check News' button
        3. View the prediction result
        4. See confidence score and probabilities
        """)
    
    # Main content area
    col1, col2 = st.columns([2, 1])

    if "news_title" not in st.session_state:
        st.session_state.news_title = ""
    if "run_prediction" not in st.session_state:
        st.session_state.run_prediction = False
    
    with col1:
        st.markdown("## Enter News Title")
        user_input = st.text_area(
            "Paste or type a news title here:",
            height=100,
            placeholder="Enter news title...",
            label_visibility="collapsed",
            key="news_title"
        )
    
    with col2:
        st.markdown("## Examples")
        st.button(
            "📌 Example 1: Real News",
            on_click=set_example_text,
            args=("Stock market rises following positive economic report",),
            use_container_width=True,
        )
        
        st.button(
            "📌 Example 2: Fake News",
            on_click=set_example_text,
            args=("Celebrity found alive after 10 years, secret government coverup",),
            use_container_width=True,
        )
    
    # Prediction button
    predict_clicked = st.button("🔍 Check News", use_container_width=True, type="primary")
    should_predict = predict_clicked or st.session_state.run_prediction

    if should_predict:
        st.session_state.run_prediction = False
        if not user_input.strip():
            st.warning("Please enter a news title!")
        else:
            with st.spinner("Analyzing..."):
                label, confidence, probabilities = predict_news(model, user_input)
                
                if label is None:
                    st.warning("Could not process the text. Please try a different title.")
                else:
                    st.markdown("---")
                    
                    # Display prediction result
                    if label == "REAL":
                        st.markdown(f"""
                        <div class="prediction-true">
                            <h2>✅ This appears to be REAL NEWS</h2>
                            <p style="font-size: 18px; color: #155724;">
                                The model predicts this is a real news article.
                            </p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="prediction-false">
                            <h2>⚠️ This appears to be FAKE NEWS</h2>
                            <p style="font-size: 18px; color: #721c24;">
                                The model predicts this is a fake news article. Be skeptical!
                            </p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    st.markdown("---")
                    
                    # Display confidence and probabilities
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("### Confidence Score")
                        st.markdown(f"""
                        <div class="confidence-bar">
                            <div class="confidence-fill" style="width: {confidence}%;">
                                {confidence:.2f}%
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with col2:
                        st.markdown("### Prediction Breakdown")
                        st.markdown(f"""
                        - **Fake News**: {probabilities[0]:.2%}
                        - **Real News**: {probabilities[1]:.2%}
                        """)
                    
                    # Display analyzed text
                    with st.expander("📝 View Cleaned Text (for analysis)"):
                        cleaned = clean_text(user_input)
                        st.markdown(f"""
                        **Original:** {user_input}
                        
                        **Cleaned:** {cleaned}
                        """)
    
    st.markdown("---")
    
    # Footer
    st.markdown("""
    <div style="text-align: center; color: #999; padding: 20px;">
        <small>
        Built with Streamlit | 
        Trained on FakeNewsNet Dataset | 
        Machine Learning Model: Multinomial Naive Bayes
        </small>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
