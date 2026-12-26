import joblib
model_package = joblib.load("cyberguard_model.joblib")  
vectorizer = model_package["vectorizer"]
model = model_package["model"]
threshold = model_package["threshold"]
message = input("Enter a message to classify: ")
clean_message = " ".join(message.split()).lower()  
numbers = vectorizer.transform([clean_message])
probabilities = model.predict_proba(numbers)[0]
reivew_index = model.classes_.tolist().index("review")
review_probability = probabilities[reivew_index]
if review_probability >= threshold:
    prediction = "review"
else:
    prediction = "routine"
print(prediction)
print(f"Probability of being 'review': {review_probability:.2f}")