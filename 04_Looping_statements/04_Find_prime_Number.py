# Program to Check Whether a Given Number is Prime or Not


num = int(input("Enter Number : "))
count = 0
if num <= 0 :
    print("Please Enter Valid Number")

elif num == 1 :
    print("1 is not considered as prime Number")

else :
    for i in range(1 , num + 1) :
        if num % i == 0 :
            count += 1
    if count == 2 :
        print("Prime Number")     
    else :
        print("Not Prime Number")
