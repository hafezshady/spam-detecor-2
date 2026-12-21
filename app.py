import streamlit as st
import joblib
import matplotlib.pyplot as plt
import pandas as pd
import sklearn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import ConfusionMatrixDisplay, classification_report
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

from model.preprocess import clean_text
grid = [
    {"clf": [MultinomialNB()], "clf__alpha": [0.05, 0.1, 0.5, 1.0],
     "tfidf__ngram_range": [(1, 1), (1, 2)]},
    {"clf": [LogisticRegression(max_iter=1000, class_weight="balanced")],
     "clf__C": [1, 10, 30], "tfidf__ngram_range": [(1, 1), (1, 2)]},
]
search = GridSearchCV(baseline, grid, scoring="f1", cv=5, n_jobs=-1)
search.fit(X_train, y_train)
print(search.best_params_, search.best_score_)
model = search.best_estimator_
pred = model.predict(X_test)
print(classification_report(y_test, pred, target_names=["ham", "spam"]))
ConfusionMatrixDisplay.from_predictions(y_test, pred, display_labels=["ham", "spam"])
plt.show()
st.write("""
         # my first app
         hello * world!*
         """)
