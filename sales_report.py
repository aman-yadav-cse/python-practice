grand_total=0
total_sales=0
with open("sales.txt","r",encoding='utf-8') as file:
    for line in file:
        parts=line.strip().split(",")
        print(f"{parts[0]}: {parts[2]} x Rs. {parts[1]} = Rs. {parts[3]}")
        grand_total+=float(parts[3])
        total_sales+=1
print(f"Grand Total is: Rs.{grand_total}")
print(f"Total number of sales is: {total_sales}")