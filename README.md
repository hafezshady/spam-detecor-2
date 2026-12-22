# Spam Message Detector

Classifies a message as spam or ham using TF-IDF with Naive Bayes or Logistic Regression
(the better one is chosen by cross-validation), with a Streamlit interface.

**Demo:** add your Streamlit Cloud link here (optional)

## Run locally

    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    jupyter notebook spam_detection.ipynb   # run all cells to create the model
    streamlit run app.py

## Dataset

UCI SMS Spam Collection. It contains SMS messages, so results on long emails may be weaker.

## Contributions

Your Name: data analysis, preprocessing, model training, Streamlit app, documentation.
