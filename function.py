# def atharv():
#     print("hello python")

# atharv()    
# atharv()    
# atharv()    

#----------------------sum------------------
# def add():
#     a=int(input("enter any number :"))
#     b=int(input("enter any number :"))
#     print(a+b)

# add()
# --------------------average---------------

# def average():
#     a=int(input("enter any number :"))
#     b=int(input("enter any number :"))
#     c=int(input("enter any number :"))
#     d=int(input("enter any number :"))
#     e=int(input("enter any number :"))
#     s=a+b+c+d+e
#     return s
# print(average())

    # print("1 - add")
    # print("2 - sub")
    # print("3 - mul")
    # print("4 - div")
    # print("5 - power")

    # a=int(input("enter any number :"))
    # b=int(input("enter any number :"))
    # ch=int(input("enter your choice number :"))

    # def add():
    #     return a+b
    # def sub():
    #     return a-b
    # def mul():
    #     return a*b
    # def div():
    #     return a/b
    # def power():
    #     return a**b
    # if ch==1:
    #     print(add())
    # elif ch==2:
    #     print(sub())
    # elif ch==3:
    #     print(mul())
    # elif ch==4:
    #     print(div())
    # elif ch==5:
    #     print(power())

# a=int(input("enter any number :"))
# b=int(input("enter any number :"))
# ch=int(input("enter your choice number :"))
# def add():
#     return a+b
# def sub():
#     return a-b
# def mul():
#     return a*b
# def div():
#     return a/b
# def power():
#     return a**b
                     
# dic={1:add,2:sub,3:mul,4:div,5:power}
# print(dic[ch]())
# ---------------------assignment question--------------------
# def table():
#     n = int(input("Enter a number: "))

#     for i in range(1, 11):
#         print(n, "x", i, "=", n * i)


# table()

# def check_even(num):
#     if num % 2 == 0:
#         print(num, "is Even")
#     else:
#         print(num, "is Odd")


# for i in range(5):
#     num = int(input("Enter a number: "))
#     check_even(num)
# def square():

#     n=int(input("enter any nnumber :"))
#     return n*n

# res=square()
# print("square =",res)
                    
# def cube():

#     n=int(input("enter any nnumber :"))
#     return n*n*n

# res=cube()
# print("cube =",res)

# def factorial(num):
#     fact = 1

#     for i in range(1, num + 1):
#         fact = fact * i

#     return fact


# num = int(input("Enter a number: "))

# result = factorial(num)

# print("Factorial =", result)    

# def reverse_number(num):
#     return int(str(num)[::-1])


# num = int(input("Enter a number: "))

# result = reverse_number(num)

# print("Reverse =", result)                       

# def sum_of_digits(num):
#     total = 0

#     while num > 0:
#         digit = num % 10
#         total = total + digit
#         num = num // 10

#     return total


# num = int(input("Enter a number: "))

# result = sum_of_digits(num)

# print("Sum of digits =", result)

# def largest(a, b, c):
#     if a >= b and a >= c:
#         return a
#     elif b >= a and b >= c:
#         return b
#     else:
#         return c

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# print("Largest number is:", largest(a, b, c))

# def calculate_salary(basic_salary):
#     hra = 20 / 100 * basic_salary
#     da = 10 / 100 * basic_salary
#     gross_salary = basic_salary + hra + da

#     print("HRA =", hra)
#     print("DA =", da)
#     print("Gross Salary =", gross_salary)


# basic_salary = float(input("Enter basic salary: "))

# calculate_salary(basic_salary)

# balance = 5000


# def check_balance():
#     print("Current Balance:", balance)


# def deposit_money():
#     global balance
#     amount = float(input("Enter amount to deposit: "))
#     balance += amount
#     print("Amount deposited successfully.")
#     print("New Balance:", balance)


# def withdraw_money():
#     global balance
#     amount = float(input("Enter amount to withdraw: "))

#     if amount <= balance:
#         balance -= amount
#         print("Please collect your cash.")
#         print("Remaining Balance:", balance)
#     else:
#         print("Insufficient balance.")


# def exit_atm():
#     print("Thank you for using the ATM.")


# # Dictionary to map choices to functions
# atm_operations = {
#     "1": check_balance,
#     "2": deposit_money,
#     "3": withdraw_money,
#     "4": exit_atm
# }


# while True:
#     print("\n----- ATM MACHINE -----")
#     print("1. Check Balance")
#     print("2. Deposit Money")
#     print("3. Withdraw Money")
#     print("4. Exit")

#     choice = input("Enter your choice: ")

#     if choice in atm_operations:
#         atm_operations[choice]()

#         if choice == "4":
#             break
#     else:
#         print("Invalid choice. Please try again.")
# ------------------------lambda---------------------
# square = lambda x:x*x
# print(square(8))