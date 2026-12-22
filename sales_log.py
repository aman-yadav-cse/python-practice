import csv
import os 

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
header=["product","price","quantity","total"]
file_exists=os.path.exists("sales.csv")
with open("sales.csv","a",newline="",encoding="utf-8") as file:
    writer=csv.writer(file)
    if not file_exists:
        writer.writerow(header)
    while True:
        product=input("Enter the name of your product: ").strip()
        if product=="":
            print("Please enter a valid name.")
            continue
        price=get_positive_float("Enter the price: ")
        quantity=get_whole_number("Enter the quantity: ")
        total=price*quantity
        writer.writerow([product,price,quantity,total])
        print("Sale saved")
        choice=input("Do you want to enter more data(Y/N)? ").strip().lower()
        if choice=="n":
            break


