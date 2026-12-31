# Load the dataset.
import pandas as pd 
dataset= pd.read_csv(r"C:\Users\1\Desktop\MLB-Internship\DAY2\Pandas_Practice_Programs\students_dataset\student-data.csv")
print(dataset.head())
# Display the first and last five rows.

print("first 5 rows\n", dataset.head())
print("last 5 rows\n", dataset.tail())
# Display dataset information.
print(dataset.info())
# Find missing values.
print("Missing Values\n" , dataset.isna())
print("sum of missing values\n", dataset.isna().sum())
# Filter data based on a condition.
new_dataset=dataset[dataset["age"]>18]
print("Filtered Dataset\n", new_dataset)
# Calculate summary statistics.
print("Mean of the dataset: ", dataset.mean(numeric_only= True))
print("Median of the dataset: ", dataset.median(numeric_only= True))
print("Standard deviation of the dataset: ", dataset.std(numeric_only= True))
print("Max value of the dataset: ", dataset.max(numeric_only= True))
print("Min value of the dataset: ", dataset.min(numeric_only= True))
print("sum of the dataset: ", dataset.sum(numeric_only= True))
print("count of the non-missing values: ", dataset.count())

