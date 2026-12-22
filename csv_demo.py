import csv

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

header=["product", "price", "quantity"]
with open("products.csv","w",newline="",encoding="utf-8") as file:
    writer=csv.writer(file)
    writer.writerow(header)
    for _ in range(5):
        while True:
            product=input("Enter the name of your product: ").strip()
            if product=="":
                print("Please enter a valid name.")
                continue
            break
        price=get_positive_float("Enter the price: ")
        quantity=get_whole_number("Enter the quantity: ")
        writer.writerow([product,price,quantity])

try:
    with open("products.csv","r",newline="",encoding="utf-8") as file:
        reader=csv.reader(file)
        next(reader)
        for row in reader:
            try:
                print(f"{row[0]}: {int(row[2])} x Rs. {float(row[1])}")
            except (ValueError,IndexError):
                print(f"Skipped damaged row: {row}")
except FileNotFoundError:
    print("products.csv was not found")
