name=input("Write Student's Name: ")
class_no= input("Write Student's Class: ")
Subjects_list=[]
Subjects_names= input("Write Subjects Name (separated with commas and space):  ")
Subjects_list=Subjects_names.split(',')
marks_list=[]
marks= input("Write Subjects marks (separated with commas and space):  ")
marks_list=marks.split(',')
total_marks=0
for i in marks_list:
    total_marks+=int(i)

avg_marks=total_marks/len(Subjects_list)
print(round(avg_marks,2))

if(avg_marks>=80):
    print("A")
elif(avg_marks>=70 and avg_marks<80):
    print("B")
elif(avg_marks>=60 and avg_marks<70):
    print("C")
elif(avg_marks>=50 and avg_marks<60):
    print("D")
else:
    print("F")