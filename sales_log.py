print("Welcome to the shop")
product=input("Enter the name of your product: ")
while True:
    try:
        price=float(input("Enter the price of the product: "))
        if price<=0:
            print("Price cannot be less or equal to 0.")
            print("Please try again.")
            continue
        break
    except ValueError:
        print("Invalid entries for price.")
        print("Try again with decimal numbers.")
        continue
while True:
    try:
        quantity=int(input("Enter the quantity of the product: "))
        if quantity<=0:
            print("quantity cannot be less or equal to 0.")
            print("Please try again.")
            continue
    except ValueError:
        print("Invalid entries for quantity.")
        print("Try again with whole numbers.")
        continue  
    total=price*quantity
    with open("sales.txt","a",encoding="utf-8") as file:
        file.write(f"{product},{price},{quantity},{total}\n")
    with open("sales.txt","r",encoding="utf-8") as file:
        contents=file.read()
    print(contents)
    choice=input("Do you want to enter more entries (Y/N): ")
    if choice.strip().lower()=="n":
        break