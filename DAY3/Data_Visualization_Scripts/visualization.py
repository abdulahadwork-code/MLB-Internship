import pandas as pd 
import matplotlib.pyplot as plt

dataset= pd.read_csv("StudentsPerformance.csv")

#Bar chart showing the average marks of each student.

dataset['Average Marks']= dataset.mean(axis=1,numeric_only=True)

plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.title("Average marks of each student")
plt.bar(dataset['Unnamed: 0'],dataset['Average Marks'])
plt.show()

#Histogram showing the distribution of Average Scores.

plt.hist(dataset["Average Marks"],bins=10)
plt.title("Distribution of Average Scores")
plt.xlabel("Average Scores")
plt.ylabel("Number of Students")
plt.show()


#Scatter plot comparing Python and Machine Learning marks.
# in this particular dataset i do not have python and machine learning as courses so i am using maths and physics

plt.scatter(dataset['Maths'],dataset['Physics'])
plt.xlabel("MATHS")
plt.ylabel("PHYSICS")
plt.title("Comparison between Maths and Physics")
plt.show()

#Pie chart showing the distribution of students by Performance category.

dataset['Performance']=dataset['Average Marks'].apply(
    lambda x : "Excellent" if x>= 90
    else "Good" if (x>=80) & (x<90)
    else "Average" if (x>=70) & (x<80)
    else "Needs Improvement"  
)
perf_count=dataset['Performance'].value_counts()
plt.pie(perf_count,labels=perf_count.index,autopct='%1.1f%%')
plt.title("Distribution of Students by Performance")
plt.show()


#Box plot to visualize the spread of marks in all subjects.
new_dataset=dataset[['Maths','Physics','Chemistry','English','Biology','Economics','History','Civics']]
plt.boxplot(new_dataset)
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.title("spread of marks in all subjects")
plt.xticks(range(1,9),new_dataset.columns,rotation=20)
plt.show()
