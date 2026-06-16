from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

emails = [
    "Win a free iPhone now",
    "Congratulations you won lottery",
    "Meeting at 10 AM",
    "Project submission tomorrow"
]

labels = ["spam", "spam", "ham", "ham"]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(emails)

model = MultinomialNB()
model.fit(X, labels)

test_email = ["Free lottery ticket"]
test_vector = vectorizer.transform(test_email)

prediction = model.predict(test_vector)

print("Prediction:", prediction[0])