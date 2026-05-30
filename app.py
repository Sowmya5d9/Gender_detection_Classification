from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load trained model and vectorizer
model = joblib.load('model.pkl')
vectorizer = joblib.load('vectorizer.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    name = request.form['name']

    # Convert name into vector
    data = vectorizer.transform([name])

    # Predict gender
    prediction = model.predict(data)[0]

    return render_template(
        'index.html',
        prediction_text=f'Predicted Gender: {prediction}'
    )

if __name__ == '__main__':
    app.run(debug=True)