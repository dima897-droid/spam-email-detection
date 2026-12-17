from pathlib import Path
import joblib

from model.preprocess import clean_text

# Path of the saved model (same folder as this file)
MODEL_PATH = Path(__file__).parent / "spam_model.pkl"

# Load the model once
model = joblib.load(MODEL_PATH)

# Take the email text and return the class and the confidence
def inference(data):
    cleaned = clean_text(data)                        # same cleaning as training
    proba = model.predict_proba([cleaned])[0]         # [ham probability, spam probability]
    label = int(proba.argmax())                       # 0 = ham, 1 = spam
    name = "Spam" if label == 1 else "Ham"
    return name, float(proba[label])
