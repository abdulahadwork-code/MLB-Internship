# Store student information in a JSON file.

import json
student_data ={
     "students": [
       {"name": "Ahad", "age": 22, "major": "Computer Science"},
       {"name": "IDKS", "age": 21, "major":"Information Technology"}
     ]
   }
with open("student.json","w") as file:
   json.dump(student_data,file,indent=4)

# Read data from a JSON file.

with open("student.json","r") as file:
   content=json.load(file)
   print(content)

# Update an existing student's information.

with open("student.json","r") as file:
    content=json.load(file)
    for student in content["students"]:
        if student["name"] == "Ahad":
            student["age"] =25
with open("student.json","w") as file:
    json.dump(content,file,indent=4)

# Add a new student to the JSON file.
with open("student.json","r") as file:
    content1=json.load(file)
    content1["students"].append({"name": "Newperson", "age": 22, "major": "Mathematics"})
with open("student.json","w") as file:
    json.dump(content1,file,indent=4)