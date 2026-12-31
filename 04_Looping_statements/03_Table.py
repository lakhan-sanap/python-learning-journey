# program to print Table of user input number using for loop

Num = int(input("Enter a Number : "))

if Num <= 0 :
    print("invalid Number")
else :
    for i in range (1, 11) :
        print(f"{Num} * {i} = {Num * i}")
