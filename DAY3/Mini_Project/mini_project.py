#How many students are in the dataset?
import pandas as pd 
import matplotlib.pyplot as plt

dataset=pd.read_csv("StudentsPerformance.csv")
print("Total number of Students\n",len(dataset))

#What is the average score for each subject?
new_list=dataset.columns
#print(new_list)
new_dataset=dataset[new_list[3:]]
average_score= new_dataset.mean(axis=0, numeric_only=True)
print("Average Score of each Subject\n",average_score)

#Who are the Top 5 performing students?
dataset['Total_marks']=new_dataset.sum(axis=1,numeric_only=True)
top_performers=dataset.sort_values(by='Total_marks',ascending=False).head()
print("Top 5 performing students\n",top_performers['Unnamed: 0'])

#Which students need improvement?
dataset['Average Score of Students']= new_dataset.mean(axis=1,numeric_only=True)
#print(dataset['Average Score of Students'])
dataset['Needs Improvement']=dataset['Average Score of Students'].apply(
    lambda x : x<70
)
print("Students that need improvement\n",dataset['Unnamed: 0'][dataset['Needs Improvement'] == True])

#Which subject has the highest class average?
highest_class_average=average_score.sort_values(ascending=False)
#print(highest_class_average)
print("Subject having highest class average:" ,highest_class_average.index[0],highest_class_average.iloc[0])

#Visualize your findings using appropriate charts.

#Visualizing average score of each subject 
plt.bar(average_score.index,average_score)
plt.ylabel("Average Score")
plt.xlabel("Subject")
plt.title("Average score of each subject")
plt.show()

#Visualizing Top 5 performing Students
plt.bar(top_performers['Unnamed: 0'],top_performers['Total_marks']) 
plt.xlabel("Students")
plt.ylabel("Total Marks")
plt.title("Top 5 performing Students")
plt.show()

# visualizing Students that need improvement
students = dataset[dataset['Needs Improvement'] == True]
plt.bar(students['Unnamed: 0'],students['Average Score of Students'])
plt.xlabel("Names of Students that needs improvement")
plt.ylabel("Average Scores")
plt.title("Students that needs improvement")
plt.show()
#Visualizing Which subject has the highest class average?
names_of_subjects=new_list[3:]
highest_subject=highest_class_average.index[0]
colors=[]
for subject in average_score.index:
    if subject == highest_subject:
        colors.append("green")
    else:
        colors.append("red")

plt.bar(names_of_subjects,average_score,color=colors)
plt.xlabel("Subjects")
plt.ylabel("Average")
plt.title("Subject having highest class average")
plt.show()