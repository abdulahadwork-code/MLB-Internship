#  Create a text file and write data into it.
with open("studentslist.txt","w") as studentslist:
    studentslist.write("Name: AbdulAhad\nName: Ali\nName: Ahmed\n ")
# Read and display file contents.
with open("studentslist.txt","r") as studentslist:
    content=studentslist.read()
    print(content)
# Append new data to an existing file.
with open("studentslist.txt","a") as studentslist:
    studentslist.write("Name: Addeel\nName: Umer")
# Count the number of lines in a file.
with open("studentslist.txt","r") as studentslist:
    lines=studentslist.readlines()
    print("Number of lines ", len(lines))

