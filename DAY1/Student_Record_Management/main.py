students_list=[]
print("----------------- Welcome to Student Record System ------------------")    
while True:
    print("1.ADD Student")
    print("2.View All Students")
    print("3.Search Student")
    print("4.Update Student Information")
    print("5.Delete Student")
    print("6.Total number of Students")
    print("7. Exit Student record Management system")

    feature=input("Please choose a feature")
    if feature == '1':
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
                except:
                    print("roll number must be a number")
                    
            while True:
                try:
                    age=int(input("Write Student's age: "))
                    if age>0:
                        break
                    print("write age greater than 0")
                except:
                    print("Age must be a number ")
 
            courses=str(input("Names of courses student is studying: "))
        
            dict_students={
                'Name': name,
                'RollNo': roll_no,
                'Age': age,
                'Courses': courses
            }
            students_list.append(dict_students)
        students_addition()
        try:
            how_many=int(input("how many students you want to add more"))
        except:
            print("write in numbers")
            how_many=0
        
        for x in range (0,how_many,1):
            students_addition()
            
    elif feature == '2':
        
        for x in students_list:
            for key,val in x.items():
                print(key,val)
                
    elif feature == '3':
        
        print("3.Search Student")
        try:
            searching=int(input(" please write roll no."))
            for x in students_list:
                if searching == x['RollNo']:
                    print(x)
        except:
            print("roll number must be numbers")

    elif feature == '4':
        try:
            updating_by_roll_no=int(input("write Roll Number you want to update"))
            for x in students_list:
                if x['RollNo']== updating_by_roll_no:
                    new_values= input("Write new values e.g (Name : Ahmed) : ")
                    key,val = new_values.split(':')
                    key,val = key.strip(),val.strip()
                    if key in ('RollNo', 'Age'):
                        val=int(val)
                    x[key]= val
                    print("UPDATED")
    
        except:
            print("invalid roll number")
    elif feature == '5':
        try:
            deleting_by_roll_no=int(input("write Roll Number you want to delete"))
            for x in students_list:
                if x['RollNo'] == deleting_by_roll_no:
                    students_list.remove(x)
                    print("deleted")
                    break
        except:
            print("invalid roll number")
    elif feature == '6':
        print("Displaying total number of students")
        print(len(students_list))
    elif feature == '7':
        answer=input("do you want to exit (y/n)").lower()
        if answer == 'y':
            print("Thank you , you are successfully exited")
            break;
        elif answer == 'n':
            continue
        else:
            print("only use y(yes) or n(no)")
    else:
        print("Choose between 1-7")
  


