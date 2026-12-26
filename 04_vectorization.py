import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer

data = pd.read_csv("cleaned_data/cleaned_notices.csv")

train = data[data['split'] == 'train']
texts = train['clean_text']
labels = train['label']

vectorizer = TfidfVectorizer(max_features=1000, ngram_range=(1, 2))
X = vectorizer.fit_transform(texts)
print(f"Shape of the TF-IDF matrix: {X.shape}")# x is training data
print (vectorizer.build_analyzer()("no fee is required"))# it will give the analyzer of the vectorizer
joblib.dump((vectorizer, X, labels), "training_data.joblib")