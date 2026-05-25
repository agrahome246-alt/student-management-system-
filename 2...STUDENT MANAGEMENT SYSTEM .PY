# STUDENT MANAGEMENT SYSTEM ...
# TOPIC USED :
# 1.FUNCTIONS
#  2. DICTIONARY
#  3. CONDITIONAL STTAEMENT
# 4. INPUT AND OUTPUT
# 
def add_student(students):
    name = input("enter student name:")
    marks =int(input("enter student marks:"))
    students[name]=marks
    print("student added successfully")

def show_students(students):
    if len(students)==0:
        print("no student recors found.")

    else:
        print("\n student records found")

        for name , marks in students .items():
            print(name,":",marks)

def search_student(students):
    name =input("enter student name to seach:")
    if name in students:
        print(name,"marks =",students[name])

    else:
        print("student not found!")

def update_student(students):
    name = input("enter student name to update :")
    if name in students:
        new_marks = int(input("enter new marks:"))
        students[name]=new_marks

        print("marks updated successfully")

    else:
        print("student not found !")

def delete_student(students):
    name = input("enter student name to delete :")
    if name in students:
        del students[name]
        print("student deleted successfully")

    else:
        print("student not found!")


students = {}       
while True:
    print(" STUDENT MANAGEMENT SYSTEM \n"\
          "1. ADD STUDENTS \n"\
          "2.SHOW STUDENTS\n"\
          "3.SEARCH STUDENTS\n"\
          "4.UPDATE STUDENTS \n"\
          "5.DELETE STUDENTS\n"\
          "6.EXIT \n") 
    
    select =int(input("enter select options (1,2,3,4,5,6) ="))

    if select ==1:
        add_student(students)

    elif select ==2:
        show_students(students)
  
    elif select ==3:
        search_student(students)

    elif select ==4:
        update_student(students)

    elif select ==5:
        delete_student(students)

    elif select ==6:
        print(" POGRAM EXISTED ") 
        break

    else:
      
      print("INVALID CHOICES TRY AGAIN !")
      






























