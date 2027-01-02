# Program to validate username with maximum 3 attempts

attempts = 1

while attempts <= 3 :
    username = input("Enter your Username : ")
    if (len(username) < 5) :
         print("Invalid Username... Please Try Again..")
         attempts += 1
         if attempts == 4 :
             print("Multiple Incorrect Request .. Account Blocked for 24 Hours .. ")
    else :
         print("Valid Username :",username)
         break