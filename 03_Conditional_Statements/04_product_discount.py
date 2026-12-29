productprice = int(input("Enter Product Price : "))

if productprice >= 10000 :
    print("🎉 Congratulations! You have received a 10% Discount.")
    discount = productprice * 0.10
    print("your Diccount : ", discount)
    finalprice = productprice - discount
    print("final price : ",finalprice)

elif productprice >= 5000 :
    print("🎉 Congratulations! You have received a 5% Discount.")
    discount = productprice * 0.05
    print("your Diccount : ", discount)
    finalprice = productprice - discount
    print("final price : ",finalprice)


elif productprice >= 2000 :
    print("🎉 Congratulations! You have received a 2% Discount.")
    discount = productprice * 0.02
    print("your Diccount : ", discount)
    finalprice = productprice - discount
    print("final price : ",finalprice)

else :
    print("No Discount...")

