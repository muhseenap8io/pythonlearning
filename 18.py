print("Enter the marks of the student ")
written_test = int(input("Enter the written test mark "))
lab_test = int(input("Enter the lab test mark "))
assignment = int(input("Enter the assignment mark "))

grade = (written_test*70)/100 + (lab_test*20)/100 + (assignment*10)/100

print("Grade is ", grade)