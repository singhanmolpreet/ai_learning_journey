import pandas as pd

# Define the full 8-month (32-week) roadmap data
roadmap = {
    "Month": [],
    "Week": [],
    "Core Topic": [],
    "Sub-Topics": [],
    "Applied Project (Finance/Health focus)": [],
    "Resources": []
}

# Monthly content definitions
content = [
    # MONTH 1: PYTHON & DATA FOUNDATIONS
    ("Month 1", [
        ("Advanced Python", "Lists/Dict Comprehensions, Decorators, Generators", "Build a Financial Transaction Logger using Classes", "Real Python, Corey Schafer (YouTube)"),
        ("Python OOP", "Classes, Inheritance, Dunder Methods", "Design a Patient Management System (Healthcare)", "FreeCodeCamp (Python OOP)"),
        ("NumPy & Vectorization", "Arrays, Slicing, Broadcasting, Linear Algebra", "Simulate 1,000 days of Stock Prices (Random Walk)", "NumPy.org Tutorials"),
        ("Advanced Pandas", "Merging, Pivoting, Grouping, Method Chaining", "Analyze 10 years of AAPL stock data", "Kaggle Pandas Course")
    ]),
    # MONTH 2: DATA ENGINEERING & STATS
    ("Month 2", [
        ("SQL for Data Science", "JOINs, CTEs, Window Functions", "Query a mock Hospital DB for High-risk patients", "Mode SQL Tutorial"),
        ("EDA & Visualization", "Matplotlib, Seaborn, Correlation Heatmaps", "Explore factors in the Heart Disease Dataset", "Google ML Crash Course"),
        ("Applied Statistics", "Distributions, Central Limit Theorem, p-values", "A/B Test: Does a specific drug lower heart rate?", "StatQuest (YouTube)"),
        ("Feature Engineering", "Lagging (Time Series), Scaling, One-Hot Encoding", "Create 'Moving Averages' features for Stocks", "Kaggle Feature Engineering")
    ]),
    # MONTH 3: CLASSICAL MACHINE LEARNING (SUPERVISED)
    ("Month 3", [
        ("Linear Regression", "MSE, R-squared, Gradient Descent", "Predict Patient BMI based on medical history", "Scikit-Learn Docs"),
        ("Logistic Regression", "Sigmoid, Binary Cross Entropy", "Predict 'Disease' (1) vs 'Healthy' (0)", "Andrew Ng (Coursera - Audit)"),
        ("Decision Trees", "Entropy, Gini Impurity, Pruning", "A bot to decide 'Buy/Sell/Hold' stock signals", "Machine Learning Mastery"),
        ("Random Forests", "Bagging, Out-of-bag error", "Risk Assessment: Predicting Readmission in Hospitals", "Fast.ai ML Course")
    ]),
    # MONTH 4: ENSEMBLES & MODEL EVALUATION
    ("Month 4", [
        ("XGBoost/LightGBM", "Boosting theory, Gradient Boosting", "Predict Stock Market Volatility Index", "XGBoost Documentation"),
        ("Hyperparameter Tuning", "GridSearch, RandomSearch, Bayesian Opt.", "Optimize a Diabetes risk prediction model", "Scikit-Learn Tutorials"),
        ("Model Evaluation", "Precision/Recall, F1-score, ROC-AUC", "Analyze 'False Negatives' in medical screening", "Kaggle Model Evaluation"),
        ("Imbalanced Data", "SMOTE, Class Weights", "Predict Rare Diseases (Imbalanced data problem)", "Imbalanced-learn Docs")
    ]),
    # MONTH 5: DEEP LEARNING FOUNDATIONS
    ("Month 5", [
        ("Neural Networks", "Layers, Activation Functions (ReLU, Softmax)", "Build a simple MLP for Multi-risk medical data", "3Blue1Brown (YouTube)"),
        ("PyTorch Basics", "Tensors, Autograd, Module class", "Predict Housing prices using a Neural Net", "PyTorch.org/tutorials"),
        ("Optimization", "Adam, RMSProp, Dropout, Learning Rates", "Fine-tune a network for Financial Time Series", "DeepLearning.ai (YouTube)"),
        ("Autoencoders", "Dimensionality reduction, Anomaly detection", "Detect Fraudulent Credit Card transactions", "TensorFlow/PyTorch Blogs")
    ]),
    # MONTH 6: TIME SERIES & SEQUENCES
    ("Month 6", [
        ("Time Series Analysis", "Stationarity, Autocorrelation (ACF/PACF)", "Decompose S&P 500 Trends from Seasonality", "Prophet (Meta) Documentation"),
        ("RNNs & LSTMs", "Hidden states, Gated units", "Predict next-day Closing Price of Crypto/Stocks", "Colah's Blog (LSTMs)"),
        ("GRUs & Transformers", "Attention Mechanism (Intuition)", "Multi-feature forecasting for patient vitals", "Jay Alammar's Blog"),
        ("Evaluation", "MAPE, SMAPE, Windowed validation", "Backtest a Trading Strategy based on AI signals", "QuantConnect (Tutorials)")
    ]),
    # MONTH 7: MLOPS & DEPLOYMENT
    ("Month 7", [
        ("API Development", "FastAPI, Request/Response body", "Create a 'Disease Risk Prediction' API", "FastAPI Docs"),
        ("Deployment (Streamlit)", "UI Components, State management", "Build a Stock Portfolio Prediction Dashboard", "Streamlit.io"),
        ("Docker", "Containers, Images, Dockerfiles", "Containerize your AI model for hospital servers", "Docker Curriculum"),
        ("Cloud (Vertex AI/GCP)", "Model Registry, Endpoints", "Deploy your model to Google Cloud", "Google Skills Path 17")
    ]),
    # MONTH 8: PORTFOLIO & CAPSTONE
    ("Month 8", [
        ("Portfolio Prep", "GitHub READMEs, Documentation", "Refine code for your 2 best projects", "GitHub Guides"),
        ("Capstone: Finance", "Deep Learning Stock Forecaster", "Final Project: End-to-end Trading Engine", "Self-Guided"),
        ("Capstone: Health", "Disease Risk Assessment Suite", "Final Project: Deployable Medical Diagnostic App", "Self-Guided"),
        ("Interview Prep", "Coding Challenges, System Design", "Review ML Design Patterns & Mock Interviews", "Interview Query / LeetCode")
    ])
]

# Fill the data
for month_label, weeks in content:
    for i, (topic, sub, project, res) in enumerate(weeks):
        roadmap["Month"].append(month_label)
        roadmap["Week"].append(f"Week {len(roadmap['Week']) + 1}")
        roadmap["Core Topic"].append(topic)
        roadmap["Sub-Topics"].append(sub)
        roadmap["Applied Project (Finance/Health focus)"].append(project)
        roadmap["Resources"].append(res)

# Export to Excel
df = pd.DataFrame(roadmap)
df.to_excel("Complete_8_Month_Applied_AI_Roadmap.xlsx", index=False)

print("Roadmap generated! File saved as 'Complete_8_Month_Applied_AI_Roadmap.xlsx'.")