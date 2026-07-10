from knowledge import disease_db

def analyze(text):

    text = text.lower()

    for symptom in disease_db:

        if symptom in text:
            return disease_db[symptom]

    return {
        "condition":"Unknown",
        "advice":"Please consult a doctor."
    }