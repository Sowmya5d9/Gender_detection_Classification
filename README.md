# Gender Detection Using Machine Learning and Flask

## Project Overview

This project predicts a person's gender based on their name using Machine Learning and a Flask web application.

The model is trained on a CSV dataset containing names and their corresponding genders. Users can enter a name through a web interface, and the system predicts whether the name is Male or Female.

## Features

* Gender prediction from names
* Machine Learning classification model
* Flask web application
* Simple and user-friendly interface
* CSV-based dataset

## Technologies Used

* Python
* Flask
* Pandas
* Scikit-learn
* HTML
* CSS
* Joblib

## Project Structure

GenderDetectionProject/

├── app.py

├── train_model.py

├── gender_dataset.csv

├── model.pkl

├── vectorizer.pkl

├── requirements.txt

├── README.md

├── templates/

│   └── index.html

└── static/

```
└── style.css
```

## Dataset Format

| ID | Name  | Gender |
| -- | ----- | ------ |
| 1  | Kanoj | Male   |
| 2  | Sneha | Female |
| 3  | Rahul | Male   |
| 4  | Priya | Female |

## Installation

### Clone Repository

git clone https://github.com/your-username/GenderDetectionProject.git

cd GenderDetectionProject

### Create Virtual Environment

python -m venv venv

### Activate Virtual Environment

Windows:

venv\Scripts\activate

### Install Dependencies

python -m pip install -r requirements.txt

## Train the Model

python train_model.py

This generates:

* model.pkl
* vectorizer.pkl

## Run the Flask Application

python app.py

Open:

http://127.0.0.1:5000

## Working

1. User enters a name.
2. Flask receives the input.
3. Machine Learning model processes the name.
4. Gender is predicted.
5. Result is displayed on the webpage.

## Algorithm

Multinomial Naive Bayes Classification

## Future Enhancements

* Larger dataset
* Higher prediction accuracy
* User authentication
* Database integration
* Deployment on cloud platforms

## Author

Sowmya Arigila

B.Tech Computer Science Engineering
