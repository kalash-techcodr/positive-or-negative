#note: this data.csv iis from 'https://huggingface.co/datasets/scikit-learn/imdb/blob/main/IMDB%20Dataset.csv?'
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


df = pd.read_csv("data.csv")


texts = df["text"]
labels = df["label"]


vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)


model = LogisticRegression()
model.fit(X, labels)


def predict_sentiment(text):
    text_vec = vectorizer.transform([text])
    return model.predict(text_vec)[0]


