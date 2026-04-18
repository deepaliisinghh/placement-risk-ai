import pickle
import os
import numpy as np

base_path = os.path.dirname(__file__)

model_3m = pickle.load(open(os.path.join(base_path, 'model_3m.pkl'), 'rb'))
model_6m = pickle.load(open(os.path.join(base_path, 'model_6m.pkl'), 'rb'))
model_12m = pickle.load(open(os.path.join(base_path, 'model_12m.pkl'), 'rb'))
salary_model = pickle.load(open(os.path.join(base_path, 'salary_model.pkl'), 'rb'))

def predict_student(cgpa, internships, skills, tier, demand):

    import numpy as np

    data = np.array([[cgpa, internships, skills, tier, demand]])

    prob_3m = model_3m.predict_proba(data)[0][1]
    prob_6m = model_6m.predict_proba(data)[0][1]
    prob_12m = model_12m.predict_proba(data)[0][1]

    salary = salary_model.predict(data)[0]

    # Risk logic (based on 6 months)
    if prob_6m > 0.7:
        risk = "Low"
    elif prob_6m > 0.4:
        risk = "Medium"
    else:
        risk = "High"

    return prob_3m, prob_6m, prob_12m, salary, risk


def recommend(cgpa, internships, skills, demand):
    suggestions = []

    if internships == 0:
        suggestions.append("Do at least 1 internship")

    if skills < 7:
        suggestions.append("Improve technical skills (DSA / Projects)")

    if cgpa < 7:
        suggestions.append("Focus on improving academic performance")

    if demand < 6:
        suggestions.append("Explore high-demand fields like IT/Data roles")

    # ✅ Default suggestion (IMPORTANT)
    if len(suggestions) == 0:
        suggestions.append("Keep applying actively and improve interview skills")

    return suggestions

def explain_risk(cgpa, internships, skills, demand, tier):
    reasons = []

    if cgpa < 7:
        reasons.append("Low academic performance")

    if internships == 0:
        reasons.append("No internship experience")

    if skills < 6:
        reasons.append("Weak technical skills")

    if demand < 5:
        reasons.append("Low market demand in chosen field")

    if tier == 3:
        reasons.append("Lower institute placement support")

    if len(reasons) == 0:
        return "Good profile with balanced strengths"

    return " + ".join(reasons)