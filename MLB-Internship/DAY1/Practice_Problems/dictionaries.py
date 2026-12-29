#create a student record dictionary
def student_record(name,age,cgpa,fee_cleared,major):
    new_dict={
        'Name': str(name),
        'Age' : int(age),
        'Cgpa': float(cgpa),
        'Fee_cleared' : bool(fee_cleared),
        'Major': str(major),
    }
    return new_dict

result=student_record('AHAD', 22 , 3.07 , True, 'BSCS')
print(result)

#Calculate average marks of students.
def avg_marks(name,programmingfundamentals,oop,dsa):
    subjects={
        'Programming fundamentals': programmingfundamentals,
        'oop': oop,
        'DSA': dsa,
    }
    total_marks= sum(subjects.values())
    avg = total_marks/len(subjects)
    new_dict={
        'Name': str(name),
        'AVG' : float(round(avg,2)),
    }
    return new_dict

result=avg_marks('AHAD', 30 , 33 , 49)
print(result)

# Count the frequency of words in a sentence
def count_frequency(String):
    new_dict={}
    if not String:
        return None
    for x in String:
        if x not in new_dict:
            new_dict[x]=1
        else:
            new_dict[x]+=1
    return new_dict
String='hellomynameisAhad'
result=count_frequency(String)
print(result)