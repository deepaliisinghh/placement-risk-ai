from predict import predict_student, recommend

prob, salary, risk = predict_student(7.5, 1, 6, 2, 5)

print("Placement Probability:", prob)
print("Expected Salary:", salary)
print("Risk Level:", risk)

print("Recommendations:")
recs = recommend(7.5, 1, 6, 5)

print(recs)   # 👈 ADD THIS LINE (very important)

for r in recs:
    print("-", r)