def get_positive_float(prompt):
    while True:
        try:
            temp_price=float(input(prompt))
            if temp_price<=0:
                print("Price cannot be less than or equal to 0.")
                continue
            return temp_price
        except ValueError:
            print("Invalid data for price.")
            print("Please try again with positive decimal numbers.")

def get_whole_number(prompt):
    while True:
            try:
                temp_quantity=int(input(prompt))
                if temp_quantity<=0:
                    print("Quantity cannot be less than or equal to 0.")
                    continue
                return temp_quantity
            except ValueError:
                print("Invalid data for quantity.")
                print("Please try again with positive whole numbers.")

print("Welcome to the shop")
while True:
    product=input("Enter the name of your product: ").strip()
    if product=="":
        print("Please enter a valid name.")
        continue
    price=get_positive_float("Enter the price: ")
    quantity=get_whole_number("Enter the quantity: ")
    total=price*quantity
    with open("sales.txt","a",encoding="utf-8") as file:
        file.write(f"{product},{price},{quantity},{total}\n")
    with open("sales.txt","r",encoding="utf-8") as file:
        contents=file.read()
    print(contents)
    choice=input("Do you want to enter more entries (Y/N): ")
    if choice.strip().lower()=="n":
        print("Please visit again.")
        break
