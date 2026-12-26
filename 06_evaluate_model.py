import pandas as pd
import joblib
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.metrics import accuracy_score 
from sklearn.metrics import precision_score, recall_score, f1_score

vectorizer, X , labels = joblib.load("training_data.joblib")
model= joblib.load("logistic_model.joblib")
data = pd.read_csv("cleaned_data/cleaned_notices.csv")

test = data[data['split'] == 'test']
texts = test['clean_text']
y_test = test['label']
X_test = vectorizer.transform(texts)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

precision = precision_score(y_test, predictions, average='weighted', pos_label="review")

recall = recall_score(y_test, predictions, average='weighted', pos_label="review")
f1 = f1_score(y_test, predictions, average='weighted', pos_label="review") 
print(f"Accuracy: {accuracy:.2f}")
print(f"Precision: {precision:.2f}")    
print(f"Recall: {recall:.2f}")
print(f"F1 Score: {f1:.2f}")

CM = confusion_matrix(y_test, predictions, labels=["review", "routine"])
print("Confusion Matrix:")
print(CM)

print("Classification Report:")
print(classification_report(y_test, predictions, labels=["review", "routine"]))

review_index = model.classes_.tolist().index("review")
print(f"Index of 'review' class: {review_index}")
probabilities = model.predict_proba(X_test)[:, review_index]


print(probabilities[:5])  # Print the first 5 probabilities for the "review" class
print(len(test))  # Print the total number of test samples
