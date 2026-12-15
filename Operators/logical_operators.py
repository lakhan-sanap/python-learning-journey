# Logical operators in Python

username = input("Enter Username : ")
password = input("Enter Password : ")

# AND Operator
print("AND Operator : ", username == "admin" and password == "1234")

# TRUTH TABLE
#     input A    |    input B    |    output Y
#     False      |    False      |    False
#     False      |    True       |    False
#     True       |    False      |    False
#     True       |    True       |    True


# OR Operator
print("OR Operator : ", username == "admin" or password == "1234")

# TRUTH TABLE
#     input A    |    input B    |    output Y
#     False      |    False      |    False
#     False      |    True       |    True
#     True       |    False      |    True
#     True       |    True       |    True


# NOT Operator
print("NOT Operator : ", not(username == "admin"))

# TRUTH TABLE
#     input A    |    output Y
#     False      |    True
#     True       |    False
