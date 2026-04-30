import pickle
from src.preprocess import clean_text

model = pickle.load(open("model/model.pkl", "rb"))
vectorizer = pickle.load(open("model/vectorizer.pkl", "rb"))

def predict_role_with_confidence(text):
    text = clean_text(text)
    vec = vectorizer.transform([text])

    prediction = model.predict(vec)[0]
    prob = model.predict_proba(vec).max()

    return prediction, prob