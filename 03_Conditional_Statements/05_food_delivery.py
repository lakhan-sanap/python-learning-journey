

print("======= Food Delivery Application =======")

foodname = ""
qty = 0
price = 0
totalprice = 0

print("Available Foods : ")

print("1. Pizza")
print("2. Burger")
print("3. VadaPav")
print("4. Pav Bhaji")

choice = int(input("Please choose your item : (1-4)\n"))

if choice == 1 :
    foodname = "Pizza"
    price = 240
    qty = int(input("Please give me quantity : "))
    totalprice = price * qty

elif choice == 2 :
    foodname = "Burger"
    price = 300
    qty = int(input("Please give me quantity : "))
    totalprice = price * qty

elif choice == 3 :
    foodname = "VadaPav"
    price = 25
    qty = int(input("Please give me quantity : "))
    totalprice = price * qty

elif choice == 4 :
    foodname = "Pav Bhaji"
    price = 50
    qty = int(input("Please give me quantity : "))
    totalprice = price * qty

else :
    print("Invalid choice.")
    exit()


print("Your order successfully placed...")
print("\n========== Your Bill ==========")
print("FoodName : ", foodname)
print("Price : ", price)
print("Quantity : ", qty)
print("TotalPrice : ", totalprice)
