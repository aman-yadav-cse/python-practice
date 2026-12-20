grand_total=0
lines_read=0
lines_skipped=0
try:
    with open("sales.txt","r",encoding="utf-8") as file:
        for line in file:
            if line.strip()=="":
                continue
            parts=line.strip().split(",")
            if len(parts)==4:
                try:
                    price=float(parts[1])
                    quantity=int(parts[2])
                    total=float(parts[3])
                except ValueError:
                    print(f"Skipped damaged line: {line.strip()}")
                    lines_skipped+=1
                    continue
                grand_total+=total
                lines_read+=1
                print(f"{parts[0]}: {quantity} x Rs. {price} = Rs. {total}")
            else:
                print(f"Skipped damaged line: {line}")
                lines_skipped+=1
    print(f"Grand total: {grand_total}")
    print(f"Sales read: {lines_read}")
    print(f"Lines skipped: {lines_skipped}")
except FileNotFoundError:
    print("sales.txt does not exist.")


