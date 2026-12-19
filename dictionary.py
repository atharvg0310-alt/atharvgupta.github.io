# dic={"name":"dev","age":18, "city":"kanpur"}
#  if "age" in dic:
#      print("exist")
# else:
#     print("does not exist")    
# e=[]
# for i in range(5):
#     name=input("enter name :")
#     dept=input("enter dept :")
#     age=int(input("enter emp age :"))
#     sal=int(input("enter emp salary :"))
#     employee={"name":name,"dept":dept,"age":age,"sal":sal}
#     e.append(employee)
# print(*e,sep="\n")
# stu_d={"name":"atharv","age":18,"course":"b.com"}
# for key,value in stu_d.items():
#     print(key,value)
# dic={"name":"ATHARV","age":"18","course":"B.COM","city":"KANPUR"}
# print(dic)
# student={"name":"ATHARV","marks":"85"}
# print("student name:",student["name"])
# print("student marks:",student["marks"])
# dic={"name":"dev","age":18, "city":"kanpur"}
# dic["roll no"]=34
# print(dic)
# dic={"name":"dev","age":18, "city":"kanpur"}
# dic.pop()
# dic={"name":"ATHARV","age":"18","course":"B.COM","city":"KANPUR"}
# i=input("enter a key value:")
# if i in dic:
#     print("exist")
# else:
#     print("does not exist")    
# countries={"INDIA":"NEW DELHI","USA":"CALIFORNIA","AUSTRALIA":"CANBERRA","JAPAN":"TOKYO","GERMANY":"BERLIN"}
# print("number of key-value pairs:",len(countries))
# products = {
#     "Laptop": 50000,
#     "Mobile": 20000,
#     "Headphones": 2000,
#     "Keyboard": 1500,
#     "Mouse": 800
# }

# print("All keys:")
# print(products.keys())

# print("All values:")
# print(products.values())

# print("All key-value pairs:")
# print(products.items())
# dic = {
#      "Laptop": 50000,
#      "Mobile": 20000,
#      "Headphones": 2000,
#      "Keyboard": 1500,
#      "Mouse": 800
#  }
# dic.values()
# print(dic)
# marks = {
#     "Maths": 85,
#     "English": 72,
#     "Science": 90,
#     "Computer": 88
# }

# highest_subject = max(marks, key=marks.get)

# print("Subject with highest marks:", highest_subject)
# print("Highest marks:", marks[highest_subject])
# students = {}

# students = {}

# for i in range(5):
#     name = input("Enter student name: ")
#     marks = int(input("Enter marks: "))
#     students[name] = marks

# print("Student Dictionary:")
# print(students)
# employees = {
#     1: {
#         "name": "Rahul",
#         "department": "HR",
#         "salary": 35000,
#         "experience": 2
#     },
#     2: {
#         "name": "Aman",
#         "department": "IT",
#         "salary": 50000,
#         "experience": 4
#     },
#     3: {
#         "name": "Priya",
#         "department": "Finance",
#         "salary": 45000,
#         "experience": 3
#     },
#     4: {
#         "name": "Riya",
#         "department": "Marketing",
#         "salary": 38000,
#         "experience": 2
#     },
#     5: {
#         "name": "Arjun",
#         "department": "IT",
#         "salary": 60000,
#         "experience": 5
#     }
# }

# print("Employees with salary greater than 40,000:")

# for employee in employees.values():
#     if employee["salary"] > 40000:
#         print(employee)