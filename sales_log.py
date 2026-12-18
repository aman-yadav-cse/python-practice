print("Welcome to the shop")
product=input("Enter the name of your product: ")
price=float(input("Enter the price of the product: "))
quantity=int(input("Enter the quantity of the product: "))
total=price*quantity
with open("sales.txt","a",encoding="utf-8") as file:
    file.write(f"{product},{price},{quantity},{total}\n")
with open("sales.txt","r",encoding="utf-8") as file:
    contents=file.read()
print(contents)