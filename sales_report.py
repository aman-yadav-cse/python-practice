import csv
grand_total=0
lines_read=0
lines_skipped=0
try:
    with open("sales.csv","r",newline="",encoding="utf-8") as file:
        reader=csv.reader(file)
        next(reader,None)
        for row in reader:
            if not row: 
                continue
            if len(row)==4:
                product=row[0].strip()
                if product=="":
                    print(f"Skipped damaged line: {row}")
                    lines_skipped+=1
                    continue
                try:   
                    price=float(row[1])
                    quantity=int(row[2])
                    total=float(row[3])
                except ValueError:
                        print(f"Skipped damaged line: {row}")
                        lines_skipped+=1
                        continue 
                grand_total+=total
                lines_read+=1
                print(f"{product}: {quantity} x Rs. {price} = Rs. {total}")
            else:
                print(f"Skipped damaged line: {row}")
                lines_skipped+=1  
    print(f"Grand total: {grand_total}")
    print(f"Sales read: {lines_read}")
    print(f"Lines skipped: {lines_skipped}")                  
except FileNotFoundError:
    print("sales.csv does not exist.")



