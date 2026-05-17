# 📰 Fake News Detection Application

A machine learning-based application that predicts whether a news article is real or fake based on its title.

## 🎯 Project Overview

This is an **end-to-end machine learning application** that:
1. **Trains a classifier** on the FakeNewsNet dataset
2. **Saves the trained model** for inference
3. **Deploys a Streamlit interface** for user interaction

### Model Performance
- **Algorithm**: Multinomial Naive Bayes with TF-IDF Vectorization
- **Accuracy**: 83.65%
- **Precision**: 85.38%
- **Recall**: 94.42%
- **F1-Score**: 0.8968

## 📁 Project Structure

```
fake-news/
├── app.py                          # Streamlit application
├── fake_news.ipynb                # Training notebook
├── FakeNewsNet.csv                # Dataset (23,196 news articles)
├── requirements.txt               # Python dependencies
├── model_artifacts/
│   ├── fake_news_model.pkl        # Trained model pipeline
│   ├── metadata.pkl               # Model metadata
│   └── model_info.txt             # Model information
└── README.md                      # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd /home/abhishek/Projects/fake-news
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 🏋️ Training the Model

The model has already been trained! But if you want to re-train:

1. **Open the Jupyter notebook:**
   ```bash
   jupyter notebook fake_news.ipynb
   ```

2. **Run all cells** to:
   - Load and explore the dataset
   - Clean and preprocess text
   - Train multiple models (Logistic Regression, Linear SVC, Multinomial NB)
   - Evaluate and select the best model
   - Save model artifacts

## 🎨 Running the Streamlit Application

1. **Start the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

2. **Access the application:**
   - The app will open in your browser at `http://localhost:8501`

3. **Using the app:**
   - Enter a news title in the text area
   - Click "Check News" to get a prediction
   - View the result with confidence scores
   - Try the provided examples for quick testing

## 📊 Dataset

**FakeNewsNet.csv** contains:
- **23,196** news articles
- **75.2%** real news
- **24.8%** fake news

### Columns:
- `title`: News headline
- `news_url`: URL of the news article
- `source_domain`: Domain of the source
- `tweet_num`: Number of tweets
- `real`: Label (1=Real, 0=Fake)

## 🔬 Model Pipeline

### Text Processing
- Lowercase conversion
- URL removal
- Email removal
- Special character removal
- Whitespace normalization
- Stopword removal

### Feature Extraction
- **TF-IDF Vectorization**
- Max features: 5,000
- N-gram range: (1, 2) - unigrams and bigrams
- English stopwords removed

### Classification
- **Multinomial Naive Bayes** classifier
- Trained on 70% of data
- Validated on 15% of data
- Tested on 15% of data

## 📈 Results

### Test Set Performance:
```
              precision    recall  f1-score   support

        Fake       0.75      0.51      0.61       863
        Real       0.85      0.94      0.90      2617

    accuracy                           0.84      3480
```

### Model Comparison (Validation Set):
| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| Logistic Regression | 0.8343 | 0.8443 | 0.9559 | 0.8967 |
| Linear SVC | 0.8271 | 0.8644 | 0.9134 | 0.8882 |
| **Multinomial NB** | **0.8366** | **0.8516** | **0.9479** | **0.8972** |

## 💡 How It Works

1. **User inputs a news title**
2. **Text is cleaned** (lowercase, remove URLs, special chars, etc.)
3. **Text is vectorized** using the trained TF-IDF vectorizer
4. **Model predicts** the class (Fake or Real) with probabilities
5. **Results are displayed** with confidence score

## ⚙️ Dependencies

- **streamlit**: Web framework for the UI
- **pandas**: Data manipulation
- **numpy**: Numerical computations
- **scikit-learn**: Machine learning library
- **joblib**: Model serialization
- **matplotlib/seaborn**: Visualization

## 📝 Example Usage

### Command Line:
```bash
streamlit run app.py
```

### In the Application:
- Enter: "Stock market reaches record high"
- Prediction: REAL (65.68% confidence)

## 🔄 Workflow Overview

```
1. Data Loading
        ↓
2. Text Cleaning
        ↓
3. Data Splitting (70-15-15)
        ↓
4. Model Training (3 models)
        ↓
5. Model Evaluation
        ↓
6. Model Selection (Best F1-Score)
        ↓
7. Save Artifacts
        ↓
8. Streamlit Deployment
        ↓
9. User Interaction
```

## 🐛 Troubleshooting

### Model not found error
- Ensure you've run all cells in the Jupyter notebook
- Check that `model_artifacts/` directory exists

### Import errors
- Install missing dependencies: `pip install -r requirements.txt`

### Port already in use
- Run: `streamlit run app.py --server.port 8502`

## 📚 Additional Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Scikit-learn Documentation](https://scikit-learn.org/)
- [FakeNewsNet Dataset](https://github.com/KaiDMML/FakeNewsNet)

## ✨ Features

- ✅ Real-time predictions
- ✅ Confidence scores
- ✅ Probability breakdown
- ✅ Text cleaning visualization
- ✅ Example news titles for quick testing
- ✅ Model performance metrics
- ✅ Responsive UI with Streamlit

## 📄 License

This project uses the FakeNewsNet dataset. Please refer to the original dataset for license information.

## 👨‍💻 Author

Created as an end-to-end machine learning project for fake news detection.

---

**Happy detecting! 📰✨**
