import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
import joblib

# Load dataset
file = pd.read_csv('gender_dataset.csv')

# Input and Output
X = file['name']
y = file['gender']

# Convert text names into numerical data
cv = CountVectorizer()
X_vector = cv.fit_transform(X)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X_vector,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = MultinomialNB()
model.fit(X_train, y_train)

# Save model and vectorizer
joblib.dump(model, 'model.pkl')
joblib.dump(cv, 'vectorizer.pkl')

print('Model Trained Successfully')