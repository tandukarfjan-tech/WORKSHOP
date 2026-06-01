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
"""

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
student_name