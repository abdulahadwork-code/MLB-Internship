import json

try:
    with open("Students_data.json","r") as file:
        students_list=json.load(file)
except FileNotFoundError:
    students_list=[]
    with open("Students_data.json","w") as file:
        json.dump(students_list,file,indent=4)
def students_addition():
            name=str(input("Write students Name: "))
            while True:
                try:
                    roll_no=int(input("Write Student's Roll number: "))
                    exists=False
                    for x in students_list:
                        if x['RollNo']==roll_no:
                            print("roll number already exists")
                            exists=True
                            break
                    if not exists:
                        break
                    
                except ValueError:
                    print("roll number must be a number")
                    
            while True:
                try:
                    age=int(input("Write Student's age: "))
                    if age>0:
                        break
                    print("write age greater than 0")
                except ValueError:
                    print("Age must be a number ")
 
            courses=str(input("Names of courses student is studying: "))
        
            dict_students={
                'Name': name,
                'RollNo': roll_no,
                'Age': age,
                'Courses': courses
            }
            students_list.append(dict_students)
            with open("Students_data.json","w") as file:
                json.dump(students_list,file,indent=4)
print("----------------- Welcome to Student Record System ------------------")    
while True:
    
    print("1.ADD Student")
    print("2.View All Students")
    print("3.Search Student")
    print("4.Update Student Information")
    print("5.Delete Student")
    print("6.Total number of Students")
    print("7.Exit Student record Management system")

    feature=input("Please choose a feature: ")
    if feature == '1':
        
        students_addition()
        try:
            how_many=int(input("how many students you want to add more"))
        except ValueError:
            print("write in numbers")
            how_many=0
        
        for x in range (0,how_many,1):
            students_addition()
            
    elif feature == '2':
            if not students_list:
                print("No Students Found")
            else:
                print("DETAILS OF ALL STUDENTS: \n")
                for x in students_list:
                    for key,val in x.items():
                        print( key,val)
                
    elif feature == '3':
        try:
            found=False
            searching=int(input(" please write roll no you want to search"))
            for data2 in students_list:
                if data2["RollNo"] == searching:
                    found=True
                    print(data2)
                    break
            if not found:
                print("Roll number not found")
        except ValueError:
            print("roll number must be numbers")
#Update student records.
    elif feature == '4':
        try:
            found=False
            updating_by_roll_no=int(input("write Roll Number you want to update"))
            for data1 in students_list:
                if data1["RollNo"] == updating_by_roll_no:
                    found=True
                    new_values= input("Write new values e.g (Name : Ahmed) : ")
                    key,val = new_values.split(':')
                    key,val = key.strip(),val.strip()
                    if key not in ("Name", "RollNo","Age","Courses"):
                        print("Invalid values , you can only enter Name,RollNo,Age,Courses")
                        break
                    if key in ('RollNo', 'Age'):
                        val=int(val)
                    if key == 'Age' and val <=0:
                        print("Age must be greater than zero")
                        break
                    if key == 'RollNo':
                        duplicate = False
                        for students in students_list:
                            if students["RollNo"] == val and students is not data1:
                                duplicate= True
                                break
                        if duplicate:
                            print("Roll Number already exists")
                            break
                    data1[key]= val
                    with open("Students_data.json","w") as file:
                        json.dump(students_list,file,indent=4)
                    print("INFORMATION UPDATED")
                    break
            if not found:
                print("Roll number not found")
            
    
        except ValueError:
            print("invalid roll number , age and roll number must be numbers")
        except (KeyError,TypeError):
            print("invalid student data")
    elif feature == '5':
        try:
            found=False
            deleting_by_roll_no=int(input("write Roll Number you want to delete"))
            
            for data3 in students_list:
                if data3["RollNo"] == deleting_by_roll_no:
                    found=True
                    students_list.remove(data3)
                    print("DELETED")
                    break
            if not found:
                print("Roll number not found")
            else:
                with open("Students_data.json","w") as file:
                    json.dump(students_list,file,indent=4)
        except ValueError:
            print("invalid roll number")

    elif feature == '6':
        print("Total number of students", len(students_list))
    elif feature == '7':
        answer=input("do you want to exit (y/n)").lower()
        if answer == 'y':
            print("Thank you , you are successfully exited")
            break
        elif answer == 'n':
            continue
        else:
            print("only use y(yes) or n(no)")
    else:
        print("Choose between 1-7")
    