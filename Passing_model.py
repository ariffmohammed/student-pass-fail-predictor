import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

data = {
    'marks': [90, 85, 78, 82, 40, 36, 55, 92, 38, 75, 88, 42, 35, 70, 60],
    'attendance': [92, 88, 75, 80, 30, 25, 40, 95, 28, 78, 85, 38, 35, 72, 65],
    'study': [8, 6, 4, 7, 2, 1, 5, 9, 3, 6, 7, 4, 2, 5, 3],
    'passed': [1, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1]
}

df = pd.DataFrame(data)

X = df[['marks', 'attendance', 'study']]
y = df['passed']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1)

model = LogisticRegression()
model.fit(X, y)

marks = int(input("Enter student marks: "))
attendance = int(input("Enter student attendance: "))
study = int(input("Enter student study hours: "))

new_student = [[marks, attendance, study]]
prediction = model.predict(new_student)

print("Result:", "Pass" if prediction[0] == 1 else "Fail")
