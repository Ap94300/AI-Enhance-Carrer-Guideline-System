# Save model and encoders for backend API
import joblib

# Assume you have these variables from your notebook after training:
# model, edu_enc, skill_enc, int_enc, career_enc, scaler

joblib.dump(model, 'model.joblib')
joblib.dump(edu_enc, 'edu_enc.joblib')
joblib.dump(skill_enc, 'skill_enc.joblib')
joblib.dump(int_enc, 'int_enc.joblib')
joblib.dump(career_enc, 'career_enc.joblib')
joblib.dump(scaler, 'scaler.joblib')
print('All model files saved!')
