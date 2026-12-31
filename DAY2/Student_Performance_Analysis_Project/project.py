#Load the dataset using Pandas.
import pandas as pd 
dataset=pd.read_csv("student_marks.csv")
print(dataset)

#Display basic information about the dataset.
print("Shape of the dataset: ", dataset.shape)
print("Names of columns: ", dataset.columns)
print("Information of the dataset: ", dataset.info())
print("Statistical information of the dataset: ", dataset.describe())

#Calculate average marks for each subject.
avg_marks = dataset.mean(numeric_only=True)
print(avg_marks)

#Identify the top 5 performing students.
dataset['total Marks']=dataset.sum(axis=1,numeric_only=True)
top_students=dataset.sort_values(by='total Marks', ascending=False).head()
print(top_students)

#Find students scoring below the average.
dataset['Average'] = dataset.mean(axis=1,numeric_only=True) # maths = it is calucating every student avg
dataset['Overall_average']= dataset['Average'].mean()
below_avg= dataset[dataset['Average']<dataset['Overall_average']]
print(below_avg["Unnamed: 0"])
dataset['below Average Students']= below_avg["Unnamed: 0"]

#Display the total number of students.
total_no=len(dataset)
print("Total Number of students",total_no)

#Save the cleaned or analyzed dataset as a new CSV file.
dataset.to_csv("analyzed_student_dataset.csv", index=False)