# Overview

As a software engineer, I wanted to practice building a program that uses a relational database to solve a real problem. I work as an insurance broker in Peru, and I often have to fill Excel files (called "tramas") with the data of many people. Mistakes in names or ID numbers can make the insurance company reject the file.

Broker Trama Manager is a Python program that reads an Excel trama, checks every ID number (DNI) and name with an online API, and saves the verified customers in a SQLite database. It uses SQL to insert, find, update and delete customers, and to link policies with their customers using a join.

To use the program, run `python main.py` and choose an option from the menu. The steps are explained below.

[Software Demo Video](https://www.youtube.com/watch?v=TrhUmrN9lAM)

# Relational Database

I am using SQLite, a relational database that is included with Python through the `sqlite3` library. The database is saved in a file called `broker.db`, and the program creates it automatically the first time it runs.

The database has two tables:

- **customers**: `dni` (primary key), `first_names`, `paternal_surname`, `maternal_surname`, `birth_date`
- **policies**: `id` (primary key), `customer_dni` (foreign key to `customers.dni`), `policy_number`, `start_date`

The program builds each SQL command, sends it to the database, and uses the results. Option 6 of the menu joins `policies` with `customers` to show each policy with the name of its customer.

# Development Environment

I used Visual Studio Code on Windows, with PowerShell as the terminal.![alt text](image.png)

The program is written in Python 3.11. It uses these libraries: `sqlite3` (database), `requests` (to call the API), `pandas` and `xlrd` (to read `.xls` files). The names and ID numbers are checked with the apiperu.dev API.

To run it:

1. Install the libraries: `pip install requests pandas xlrd`
2. Create a file called `config.py` with your apiperu.dev token: `TOKEN = "your-token-here"`
3. Put your Excel file in the project folder and run `python main.py`

Menu options:

1. Check an Excel file (reads the file and checks each DNI and name)
2. Find a customer
3. Set a birth date
4. Delete a customer
5. Add a policy
6. Show policies with customer

The program reads the `Afiliados` sheet of the Sanitas trama format.

# Useful Websites

- [Python sqlite3 documentation](https://docs.python.org/3/library/sqlite3.html)
- [SQLite documentation](https://www.sqlite.org/docs.html)
- [pandas documentation](https://pandas.pydata.org/docs/)
- [apiperu.dev](https://apiperu.dev)

# Future Work

- Make a web app so I can use it from my phone when I am working in the street
- Support the trama formats of other insurance companies
- Write the corrected names back into the Excel file
- Add a menu option to list all customers
