import joblib
from datetime import datetime

vectorizer, X, label = joblib.load("training_data.joblib")
model = joblib.load("logistic_model.joblib")
threshold = 0.5  # Set your desired threshold value
model_package={
    "vectorizer": vectorizer,
    "model": model,
    "threshold": threshold,
    "created_on": str(datetime.now()),
    "algorithm": "Logistic Regression",
    "vectorization": "TF-IDF"
}
joblib.dump(model_package, "cyberguard_model.joblib")

saved_model = joblib.load("cyberguard_model.joblib")
print("Saved Model Details:", saved_model)
print(f"Model created on: {saved_model['created_on']}")
print(f"Algorithm used: {saved_model['algorithm']}")
print(f"Vectorization method: {saved_model['vectorization']}")
print("classes:", saved_model['model'].classes_)
