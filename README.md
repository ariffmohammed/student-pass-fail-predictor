
Student Pass/Fail Predictor 🎓
A Machine Learning model that predicts whether a student will pass or fail based on their marks, attendance and study hours.
How It Works
The model is trained on student data using Logistic Regression. Once trained, it takes input from the user and predicts the outcome based on patterns it learned from the training data.
Rules Used in Training Data

	∙	Marks below 35 = likely to fail
	∙	Attendance below 35 = likely to fail
	∙	Study hours are variable
How to Run

python3 student_predictor.py


Example

Enter student marks: 80
Enter student attendance: 75
Enter student study hours: 6
Result: Pass

Enter student marks: 25
Enter student attendance: 20
Enter student study hours: 1
Result: Fail


Libraries Used
	∙	Pandas — data preparation
	∙	Scikit-learn — ML model and training
Part of My Learning Journey
Built as my first Machine Learning project. I am a 2nd semester B.E Computer Science student at VTU, Bengaluru teaching myself AIML from scratch.