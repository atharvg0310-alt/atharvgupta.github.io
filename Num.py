# import numpy
# lis=numpy.array([47,97,76,56,45,64,34,89,75,98])
# print(numpy.mean(lis))

# import numpy as np
# a=np.array(76)
# print(a.min)
# print(type(a))

# import numpy as np
# lis=np.array([[87,46,65,87],[56,84,23,76],[87,87,67,35],[6,3,76,45],[76,97,35,65]],dtype=str)
# print(lis)

#-----------------numpy assignment--------------------
# import numpy as np
# sal=np.array([12000,65000,129700,76000,7600,78000,65099,769800,60000,30000])
# max=np.max(sal)
# min=np.min(sal)
# avg=np.mean(sal)
# tot=np.sum(sal)

# print("employee salaries :",sal)
# print("maximum salary :",max)
# print("minimum salary :",min)
# print("average salary :",avg)
# print("total salary :",tot)

# import numpy as np

# lis = np.array([
#     [10, 20, 30],
#     [40, 50, 60]
# ])

# print(lis[0, 0])  
# print(lis[1, 2])  

# import numpy as np

# arr = np.array([
#     [10, 20, 30, 40],
#     [50, 60, 70, 80],
#     [90, 100, 110, 120],
#     [130, 140, 150, 160]
# ])

# print("Second row:", arr[1, :])
# print("Third column:", arr[:, 2])
# print("First two rows:")
# print(arr[:2, :])
# print("Last two columns:")
# print(arr[:, -2:])

# import numpy as np

# marks = np.array([75, 82, 68, 90, 85, 72, 88, 79, 95, 76])

# average = np.mean(marks)

# print("Marks of 10 students:", marks)
# print("Average Marks:", average)


# import numpy as np
# lis=np.array([12000,65000,129700,76000,7600,78000,65099,769800,60000,30000])
# max=np.max(lis)
# min=np.min(lis)

# print("maximum :",max)
# print("minimum :",min)

# import numpy as np

# lis = np.array([10, 20, 30, 40, 50, 60, 70, 80])

# print("Elements [20, 30, 40]:", lis[1:4])

# print("Elements [40, 50, 60, 70]:", lis[3:7])

# print("Every second element:", lis[::2])

# import numpy as np

# sales=np.array([23000,78000,56000,54000,87000])
# avg=np.mean(sales)

# print("average sales :",avg)

# import numpy as np

# marks = np.array([75, 82, 68, 90, 85, 72, 88, 79, 95, 76])

# total = np.sum(marks)

# print("Total Marks:", total)

# import numpy as np
# marks = np.array([75, 82, 68, 90, 85, 72, 88, 79, 95, 76])

# sorted_marks = np.sort(marks)

# print("Student Marks:", marks)
# print("Marks in Ascending Order:", sorted_marks)

# import numpy as np

# marks = np.array([75, 35, 82, 28, 90, 45, 30, 67, 39, 80])

# marks[marks < 40] = 0

# print("Updated Marks:", marks)

# import numpy as np
# lis=np.array([45,76,98,67,87])
# print(lis[[1,2,3]])

#--------------------assignment-2-------------------

# import numpy as np
# lis=np.array([34,98,67,56,54,34,98,67,76,45])
# result=lis[lis>50]
# print(result)

# import numpy as np
# lis=np.array([34000,98000,67000,56000,54000,34000,98000,67000,76000,45000])
# result=lis[lis>50000]
# print(result)

# import numpy as np
# lis=np.sort([34,98,67,56,54,34,98,67,76,45])
# print(lis)

# import numpy as np
# lis=np.array([34,98,67,56,54,34,98,67,76,45])
# sorted=np.sort(lis)[::-1]
# print(lis)

# import numpy as np
# lis=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# reshape=lis.reshape(3,4)
# print(reshape)

# import numpy as np
# lis=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# arr_2d=lis.reshape(2,6)
# print(arr_2d)
# arr_1d=arr_2d.reshape(-1)
# print(arr_1d)

# import numpy as np
# lis=np.array([34,98,67,56,54,34,98,67,76,45])
# marks=np.append(lis,[56,74])
# print(marks)

# import numpy as np
# lis=np.array([65,65,45,43,56])
# ins=np.insert(lis,2,25)
# print(ins)

# import numpy as np
# arr=np.array([[1,2,3],[4,5,6],[7,8,9]])
# new=[10,11,12]
# arr=np.insert(arr,1,new,axis=0)
# print(arr)

# import numpy as np

# employees = np.array([
#     [101, 30000],
#     [102, 35000],
#     [103, 40000],
#     [104, 45000]
# ])

# # Append one new employee row
# new_employee = np.array([[105, 50000]])

# employees = np.append(employees, new_employee, axis=0)

# print("Updated Employee Data:")
# print(employees)

# import numpy as np

# arr = np.arange(1, 13)

# # Split the array into 3 equal parts
# parts = np.split(arr, 3)

# print("First array:", parts[0])
# print("Second array:", parts[1])
# print("Third array:", parts[2])

# import numpy as np

# arr = np.array([10, 20, 30, 40, 50])

# # Create a copy and a view
# copy_arr = arr.copy()
# view_arr = arr.view()

# # Change the first element
# copy_arr[0] = 100
# view_arr[0] = 200

# print("Original array:", arr)
# print("Copy array:", copy_arr)
# print("View array:", view_arr)

# import numpy as np

# marks = np.array([
#     [75, 80, 85],
#     [65, 70, 78],
#     [88, 92, 90]
# ])

# # Print each element one by one
# for row in marks:
#     for element in row:
#         print(element)

import numpy as np

ages = np.array([22, 25, 28, 32, 36, 30, 40, 27, 35, 24])

# Filter ages between 25 and 35
filtered_ages = ages[(ages >= 25) & (ages <= 35)]

print("Employees aged between 25 and 35:", filtered_ages)