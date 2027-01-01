import pandas as pd 
dataset= pd.read_csv("StudentsPerformance.csv")

#Check for missing values.
print(dataset.isnull())
print(dataset.isnull().sum())

#Remove duplicate records (if any).
print("Duplicated Records: \n", dataset.duplicated())

#Rename one or more columns.
dataset.rename(columns={'math score': 'MATH SCORE','reading score': 'READING SCORE'}, inplace=True)
#print(dataset)

#Create a new column named Average_Score by calculating the average marks across all subjects.
print(dataset.info())
dataset['Average_Score']= dataset.mean(axis=1,numeric_only=True)
print(dataset)

#Create another column named Performance using the following criteria:
#Excellent → Average Score ≥ 90
#Good → Average Score between 80 and 89
#Average → Average Score between 70 and 79
#Needs Improvement → Average Score below 70

dataset['Performance']=dataset['Average_Score'].apply(
    lambda x : "Excellent" if x>= 90
    else "Good" if (x>=80) & (x<90)
    else "Average" if (x>=70) & (x<80)
    else "Needs Improvement"  
)

#Save the cleaned dataset as cleaned_student_performance.csv.
dataset.to_csv("cleaned_student_performance.csv",index=False)