# Python Practice
These are some of the scripts I have written to practice and learn basics of Python for automation.

## Scripts
- `invoice.py` : Asks user to enter product name, price and quantity then prints total price.
- `greeter.py` : Asks user to enter their name and age and then prints greeting and their age next year.
- `notes.py` : Asks the user to enter their name and 3 skills they want to learn. Creates a new file `notes.txt` and stores name and skills line by line.
- `sales_log.py` : Asks user to enter product name, price and quantity. Then creates/appends to the file `sales.csv` to store multiple data together and print them line by line.
- `sales_report.py` : Opens the file `sales.csv` and prints its contents line by line. Also prints the grand total, the number of sales read and the number of lines skipped.

## How to run

1. Install Python 3.
2. Open a terminal in this folder.
3. Run one of these:

   - `python invoice.py`
   - `python greeter.py`
   - `python notes.py`
   - `python sales_log.py`
   - `python sales_report.py`
   
`sales_report.py` reads `sales.csv`, which `sales_log.py` creates, so run `sales_log.py` first.
   
       

## Examples

## invoice.py
```
welcome to the shop
enter the name of your product:notebook
enter the price of the product:45.5
enter the quantity of the product:3
notebook X 3 = Rs.136.5
```

## greeter.py
```
Enter your name: Aman
Enter your age: 18
Hello Aman, next year you will be 19.
```

## sales_report.py
```
notebook: 3 x Rs. 45.5 = Rs. 136.5
Skipped damaged line: ['', '100.0', '1', '100.0']
pen,blue: 5 x Rs. 10.0 = Rs. 50.0
Skipped damaged line: ['pen,black', '10.0', '2', 'abc']
cover: 2 x Rs. 50.0 = Rs. 100.0
Skipped damaged line: ['pen', '10', '10']
Grand total: 286.5
Sales read: 3
Lines skipped: 3
```
## Note
- Data files like `sales.csv` aren't included in the repository. `sales.csv` is created when you run sales_log.py.

