import csv
from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl import load_workbook
import sys

lines_read=0
lines_skipped=0
total_quantity = 0
total_revenue = 0

wb=Workbook()
ws=wb.active
ws.title="sales"

try:
    with open("sales.csv","r",newline="",encoding="utf-8") as file:
        reader=csv.reader(file)
        header=next(reader,None)
        if header is None:
            print("sales.csv is empty")
            sys.exit()
        ws.append(header)
        for cell in ws[1]:
            cell.font = Font(bold=True)
        for row in reader:
            if not row:
                continue
            if len(row)==4:
                product=row[0].strip()
                if not product:
                    lines_skipped+=1
                    continue
                try:
                    price=float(row[1])
                    quantity=int(row[2])
                    total=float(row[3])
                    lines_read+=1
                    ws.append([product,price,quantity,total])
                    total_quantity += quantity
                    total_revenue +=total
                except ValueError:                    
                    lines_skipped+=1
                    continue
            else:
                lines_skipped+=1
    last_row=ws.max_row
    if lines_read == 0:
        print("No valid sales found in sales.csv.")
        sys.exit()
    total_row=last_row+1
    ws[f"A{total_row}"]="Total"
    ws[f"C{total_row}"]=f"=SUM(C2:C{last_row})"
    ws[f"D{total_row}"]=f"=SUM(D2:D{last_row})"
    for cell in ws[total_row]:
        cell.font=Font(bold=True)

    for row in range(2,total_row+1):
        ws[f"B{row}"].number_format="#,##0.00"
        ws[f"D{row}"].number_format="#,##0.00"
    
    ws.column_dimensions["A"].width=20
    ws.column_dimensions["B"].width=12
    ws.column_dimensions["C"].width=12
    ws.column_dimensions["D"].width=12
    wb.save("sales.xlsx")
    print(f"Total number of sales: {lines_read}")
    print(f"Number of damaged lines skipped: {lines_skipped}")
    print(f"Total units sold: {total_quantity}")
    print(f"Total revenue: Rs. {total_revenue:.2f}")


    wb=load_workbook("sales.xlsx")
    ws=wb.active
    for row in ws.iter_rows(min_row=2, values_only=True):
        print(row)
except FileNotFoundError:
    print("sales.csv not found.")