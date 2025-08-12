# Fraud Detection RAG System with LLM

An intelligent fraud detection system that combines Retrieval-Augmented Generation (RAG) with Large Language Models (LLM) to analyze credit card transactions for potential fraud.

## 🚀 Features

- **RAG System**: Retrieves relevant fraud patterns from knowledge base
- **LLM Integration**: Uses Google Gemini for intelligent fraud analysis
- **Real Data**: Works with actual credit card fraud datasets
- **Vector Database**: ChromaDB for efficient knowledge retrieval
- **Rule-based Fallback**: Ensures system reliability
- **Comprehensive Evaluation**: Precision-recall analysis and threshold optimization

## 📋 Prerequisites

- Python 3.8+
- Google Gemini API key
- Required Python packages (see Installation)

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd MLSamples
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your API key**
   - Get a Google Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Replace `'your_api_key_here'` in the notebook with your actual API key

4. **Download the dataset**
   - Download the [Credit Card Fraud Detection dataset](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
   - Place `creditcard.csv` in the `data/` directory
   - Or run the provided data download script

## 📊 Dataset

The system uses the [Credit Card Fraud Detection dataset](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) which contains:
- 284,807 transactions
- 492 fraudulent transactions (0.173% fraud rate)
- 28 anonymized features (V1-V28) from PCA transformation
- Additional synthetic features for comprehensive analysis

## 🏗️ Architecture

### Components

1. **Data Processing**: Loads and prepares credit card transaction data
2. **Knowledge Base**: Stores fraud patterns and merchant profiles
3. **Vector Database**: ChromaDB for semantic search
4. **RAG System**: Retrieves relevant knowledge for each transaction
5. **LLM Analysis**: Google Gemini for intelligent fraud assessment
6. **Rule-based Fallback**: Ensures system reliability
7. **Evaluation**: Comprehensive performance metrics

### Workflow

1. **Transaction Input** → 2. **Query Generation** → 3. **Knowledge Retrieval** → 4. **LLM Analysis** → 5. **Risk Assessment** → 6. **Action Recommendation**

## 📖 Usage

### Basic Usage

1. **Open the main notebook**
   ```bash
   jupyter notebook fraud_detection_rag_system_llm.ipynb
   ```

2. **Run cells in order**
   - Cell 1: Imports and setup
   - Cell 2: Configuration (add your API key)
   - Cell 3: Data loading
   - Cell 4: Knowledge base creation
   - Cell 5: Vector database initialization
   - Cell 6: RAG system with LLM
   - Cell 7: Evaluation and testing

### Alternative: Rule-based Version

For testing without LLM API calls, use `fraud_detection_rag_system_fixed.ipynb` which includes:
- All the precision-recall curve fixes
- Rule-based analysis only
- No API key required

### Example Transaction Analysis

```python
# Sample transaction
transaction = {
    'amount': 1500.00,
    'merchant_category': 'electronics',
    'payment_method': 'card_not_present',
    'timestamp': '2024-03-15 02:30:00',
    'hour': 2,
    'location_risk': 'high',
    'is_night': 1,
    'is_weekend': 0,
    'time_since_last': 0.5
}

# Analyze transaction
analysis = fraud_rag.analyze_transaction(transaction)
print(f"Risk Score: {analysis['risk_score']}/10")
print(f"Risk Level: {analysis['risk_level']}")
```

## 🔧 Configuration

### API Keys
- **Google Gemini API**: Required for LLM analysis
- **Environment Variables**: Set `GOOGLE_API_KEY` for API access

### Models
- **Embedding Model**: `all-MiniLM-L6-v2` (fast) or `all-mpnet-base-v2` (accurate)
- **LLM Model**: `gemini-2.5-flash` (recommended)

### Thresholds
- **Fraud Detection**: Configurable risk thresholds (1-10 scale)
- **Risk Levels**: Low (<3), Medium (3-6), High (>6)

## 📈 Performance

### Metrics
- **Precision**: Accuracy of fraud predictions
- **Recall**: Percentage of actual fraud detected
- **F1-Score**: Balanced measure of precision and recall
- **AUC-ROC**: Overall model performance
- **Business Impact**: False positive/negative rates

### Results
- **Rule-based**: Fast, explainable, moderate accuracy
- **LLM-based**: Intelligent, context-aware, high accuracy
- **Hybrid**: Combines best of both approaches

## 🛡️ Security

### Data Protection
- No sensitive data stored in repository
- API keys excluded via .gitignore
- Synthetic features for demonstration

### Best Practices
- Use environment variables for API keys
- Implement rate limiting for API calls
- Add error handling and fallbacks
- Monitor API usage and costs

## 🔍 Troubleshooting

### Common Issues

1. **API Key Error**
   - Ensure API key is valid and active
   - Check environment variable setup
   - Verify Google Cloud project configuration

2. **JSON Parsing Error**
   - LLM response format issues
   - Use fallback rule-based analysis
   - Check prompt engineering

3. **Memory Issues**
   - Reduce sample size for testing
   - Use smaller embedding models
   - Clear notebook outputs

### Debug Mode

Enable debug mode by setting:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📝 License

This project is for educational and research purposes. Please ensure compliance with data usage agreements and API terms of service.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📞 Support

For issues and questions:
- Check the troubleshooting section
- Review the notebook comments
- Open an issue on GitHub

## 🔮 Future Enhancements

- [ ] Real-time transaction processing
- [ ] Multi-language support
- [ ] Advanced feature engineering
- [ ] Ensemble methods
- [ ] Production deployment
- [ ] API endpoint creation
- [ ] Dashboard interface
- [ ] A/B testing framework

---

**Note**: This is a demonstration system. For production use, ensure proper security measures, data privacy compliance, and thorough testing.
