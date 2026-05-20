# Car Rental System

A Python + MS SQL Server based Car Rental Management System.

## Setup (SQL Server)

Open a new terminal and run:
```
sqlcmd -U sa
password: examlyMssql@123
1> create database appdb
2> go
1> use appdb
2> go
```

## Project Structure

```
Project/
├── exception/
│   └── rental_not_found_exception.py
├── model/
│   └── rental.py
├── repository/
│   └── rental_management.py
├── util/
│   └── db_util.py
├── main.py
└── tests.py
```

## Run the Application

```bash
cd Project
python3 main.py
```

## Run Tests

```bash
cd Project
pip install pytest
python3 -m pytest tests.py -v
```

## Notes
- The `appdb` database must be created in SQL Server before running.
- All classes and methods are declared as `public`.
