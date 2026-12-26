import joblib
from sklearn.linear_model import LogisticRegression

vectorizer, X, labels = joblib.load("training_data.joblib")
model = LogisticRegression(max_iter=1000)
model.fit(X, labels)
message = ["no fee is required",
           "the contract is void",
           "the tenant must pay the rent on time",
           "the landlord is responsible for repairs",
           "the lease agreement is legally binding",
           "we have a placement oppurtunity from google"
           ]

numbers = vectorizer.transform(message)
predictions = model.predict(numbers)

for msg, label in zip(message, predictions):#merge with zip two columns
    print(f"{msg}=> {label}")
joblib.dump(model, "logistic_model.joblib")    
