""""
print("Hello, World!")
name = "RAM"
faculty="computer science"
dob = "02/02/2002"
print("Hello, "+ name +  "! " + "You're a student of " + faculty +  " and your date of birth is " +dob)


#check data type
print(f"Type of name: {type(name)}")
print(f"Type of faculty: {type(faculty)}")
print(f"Type of dob: {type(dob)}")



name, faculty, dob, ="hari", "BCA", "02/02/2002"

x, y = 10, 20
print("Before swap: x=", x, "y=", y)
x, y = y, x
print("after swap: x=", x, "y=", y)


student_info = ["Ram", 21, 3.33]
name, age, score = student_info
print("Unpacked:", name, age, score)
name1, *others= student_info
print("Name", name1)
print("others", others)


student_name= ["Ram", "Shyam", "Sita", "Gita"]
print("\nFirst student:", student_name[0])
print("Last student:", student_name[-1])
print("\nFirst three:", student_name[0:3])
print("Student from every index 1 to end:", student_name[:1])
print("Every second student:", student_name[::2])

#list operation
student_names.append("Eve")
print("After appending eve:", student_names)

#list comprehension
  


student_record = ("Alice", 20, 85.5 "computer science")
print("Student record Tuple:", student_record)

print("Name:", student_record[0])
print("age:", student_record[1])

name, age, score, department = student_record
print("Unpacked:" name, "is", age, "year old", "scored",score, is)
"""

print("\n--- Sets ---")
print("="*50)
course_A ={"Alice", "Bob", "Charlie", "Diana"}
course_B ={"Charlie", "Diana", "Eve", "Frank"}

print("Course A student:", course_A)
print("Course B student:", course_B)

print("\nStudents in both courses:",course_A & course_B)
print("\nStudents in either courses:",course_A | course_B)
print("Only one course A:",course_A - course_B)
print("Only in one course:",course_A ^ course_B)

scores_with_duplicates = [85, 92, 85, 78, 92, 85]
unique_scores = list(set (scores_with_duplicates))
print("\nOrfinal scores")