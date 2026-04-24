# print("My Name is Mohammad Arsalan")
# print( "Adress:Siwan Bihar" )
# Name = "Md Arsalan"
# Age = 27
# date_of_birth = "02/01/1998"
# Salary = 45000
# print(Name)
# print(Age)
# print (date_of_birth)

# a = 20
# b = 30
# c = 3500
# print(a+b+c)

# a = 300
# b = 4500
# print(a-b)

# a = 450000
# b = 847500
# print(a*b)

# a=654
# b= 145
# print(a/b)

import csv

with open("data2.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
        

    x = 999987
    Y = 888787
    print(x*y)
    