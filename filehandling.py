# fob =open("python.txt",'a')
# total_char=fob.write("welcome to azgar")
# fob.close()
# print("result",total_char)
# fob =open("python.txt",'r')
# text=fob.read(5)
# print(text)
# fob =open("python.txt",'w')
# text=fob.write("my name is akbar\nmy name is amar\nmy name is anthony\nmy name is arshdeep")
# fob.close()
# fob =open("python.txt",'w')
# text=fob.writelines(["my name is akbar\nmy name is amar\nmy name is anthony\nmy name is arshdeep"])
# fob.close()
# fob =open("python.txt",'r')
# mylist = fob.readlines()
# print(mylist[len(mylist)-1])
# fob.close()
# ----------------------assignment-----------------------
# Student Information

# name = input("Enter Student Name: ")
# age = input("Enter Age: ")
# course = input("Enter Course: ")
# marks = input("Enter Marks: ")

# file = open("student.txt", "w")

# file.write("Student Name: " + name + "\n")
# file.write("Age: " + age + "\n")
# file.write("Course: " + course + "\n")
# file.write("Marks: " + marks + "\n")

# file.close()

# print("Student information stored successfully in student.txt")

# Multiple Employee Records

# file = open("employees.txt", "w")

# for i in range(5):
#     name = input("Enter employee name: ")
#     file.write(name + "\n")

# file.close()

# print("All employee names stored successfully in employees.txt")

# Count Characters

# file = open("paragraph.txt", "r")

# data = file.read()
# count = len(data)

# file.close()

# print("Total number of characters:", count)

# Display First Record

# file = open("employees.txt", "r")

# first_record = file.readline()

# print("First Employee Record:", first_record)

# file.close()

# Display First Five Records

# file = open("students.txt", "r")

# for i in range(5):
#     record = file.readline()
#     print(record, end="")

# file.close()

# name = input("Name: ")
# age = input("Enter Student ID: ")
# course = input("Enter Course: ")
# marks = input("Enter Marks: ")

# file = open("student.txt", "w")

# file.write("Name: " + name + "\n")
# file.write("Student ID: " + age + "\n")
# file.write("Course: " + course + "\n")
# file.write("Marks: " + marks + "\n")

# file.close()

# Student Record Management

# while True:
#     print("\n--- Student Record Management ---")
#     print("1. Add Student")
#     print("2. View All Students")
#     print("3. View First Student")
#     print("4. Exit")

#     choice = input("Enter your choice: ")

#     if choice == "1":
#         student_id = input("Enter Student ID: ")
#         name = input("Enter Student Name: ")
#         course = input("Enter Course: ")
#         marks = input("Enter Marks: ")

#         file = open("students.txt", "a")

#         file.write(student_id + "," + name + "," + course + "," + marks + "\n")

#         file.close()

#         print("Student record added successfully.")

#     elif choice == "2":
#         file = open("students.txt", "r")

#         print("\n--- All Students ---")

#         for record in file:
#             print(record, end="")

#         file.close()

#     elif choice == "3":
#         file = open("students.txt", "r")

#         first_student = file.readline()

#         print("\n--- First Student ---")
#         print(first_student)

#         file.close()

#     elif choice == "4":
#         print("Program exited.")
#         break

#     else:
#         print("Invalid choice. Please try again.")

# Display Complete File

# file = open("student.txt", "r")

# content = file.read()

# print(content)

# file.close()

# Count Employees

# file = open("employees.txt", "r")

# count = 0

# for line in file:
#     count += 1

# file.close()

# print("Total number of employees:", count)


