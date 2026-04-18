import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
import pickle

# Load dataset
import os

base_path = os.path.dirname(__file__)
data_path = os.path.join(base_path, '../data/student_data.csv')

df = pd.read_csv(data_path)

# Features (inputs)
X = df[['cgpa', 'internships', 'skills_score', 'institute_tier', 'demand_index']]

# Targets
y_3m = df['placed_3m']
y_6m = df['placed_6m']
y_12m = df['placed_12m']
y_salary = df['salary']

# Train models
model_3m = RandomForestClassifier()
model_6m = RandomForestClassifier()
model_12m = RandomForestClassifier()

model_3m.fit(X, y_3m)
model_6m.fit(X, y_6m)
model_12m.fit(X, y_12m)

salary_model = RandomForestRegressor()
salary_model.fit(X, y_salary)

# Save models
pickle.dump(model_3m, open('model_3m.pkl', 'wb'))
pickle.dump(model_6m, open('model_6m.pkl', 'wb'))
pickle.dump(model_12m, open('model_12m.pkl', 'wb'))
pickle.dump(salary_model, open('salary_model.pkl', 'wb'))

print("✅ Models trained and saved!")