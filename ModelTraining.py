from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

texts = [
    "free money now",
    "win cash prize",
    "claim your reward",
    "exclusive offer just for you",
    "limited time deal",
    "urgent claim now",
    "meeting at office",
    "project discussion tomorrow",
    "schedule team meeting",
    "budget review session",
    "client call at 5pm",
    "office presentation update",
] * 20

labels = [
    1,1,1,1,1,1,
    0,0,0,0,0,0
] * 20

X_train, X_test, y_train, y_test = train_test_split(
    texts,
    labels,
    test_size=0.25,
    random_state=42,
    stratify=labels
)

pipeline = Pipeline([
    ("vectorizer", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

pipeline.fit(X_train, y_train)

predictions = pipeline.predict(X_test)
probabilities = pipeline.predict_proba(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))
print("Confusion Matrix:\n", confusion_matrix(y_test, predictions))
print("Classification Report:\n", classification_report(y_test, predictions))

sample = ["free lottery prize"]
print("Custom Prediction:", pipeline.predict(sample))
print("Probability:", pipeline.predict_proba(sample))
