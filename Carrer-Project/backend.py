
from flask import Flask, request, jsonify
import numpy as np
import pandas as pd
import joblib
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Load model and encoders (update filenames as needed)
model = joblib.load('model.joblib')
edu_enc = joblib.load('edu_enc.joblib')
skill_enc = joblib.load('skill_enc.joblib')
int_enc = joblib.load('int_enc.joblib')
career_enc = joblib.load('career_enc.joblib')
scaler = joblib.load('scaler.joblib')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    age = data.get('age')
    education = data.get('education')
    skills = data.get('skills', [])
    interests = data.get('interests', [])

    # Encode education
    education_encoded = edu_enc.transform([education])[0]
    # Encode skills
    skill_vector = np.zeros(len(skill_enc.classes_))
    for skill in skills:
        if skill in skill_enc.classes_:
            skill_vector[np.where(skill_enc.classes_ == skill)[0][0]] = 1
    # Encode interests
    interest_vector = np.zeros(len(int_enc.classes_))
    for interest in interests:
        if interest in int_enc.classes_:
            interest_vector[np.where(int_enc.classes_ == interest)[0][0]] = 1

    # Prepare DataFrame with correct feature names
    feature_dict = {'Age': [age], 'Education': [education_encoded]}
    for i, skill in enumerate(skill_enc.classes_):
        feature_dict[f'Skill_{skill}'] = [skill_vector[i]]
    for i, interest in enumerate(int_enc.classes_):
        feature_dict[f'Interest_{interest}'] = [interest_vector[i]]
    input_df = pd.DataFrame(feature_dict)

    # Scale age using DataFrame
    input_df['Age'] = scaler.transform(input_df[['Age']])

    # Predict
    predicted_career = model.predict(input_df)[0]
    career = career_enc.inverse_transform([predicted_career])[0]
    return jsonify({'career': career})

if __name__ == '__main__':
    app.run(debug=True)
