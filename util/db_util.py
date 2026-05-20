import pyodbc


class DBConnection:
    def __init__(self):
        self.connection = pyodbc.connect(
            'DRIVER={ODBC Driver 17 for SQL Server};'
            'SERVER=localhost,1433;'
            'DATABASE=appdb;'
            'UID=sa;'
            'PWD=examlyMssql@123'
        )
        self._cursor = self.connection.cursor()
        self._initialize_schema()

    def _initialize_schema(self):
        self._cursor.execute("""
            IF NOT EXISTS (
                SELECT * FROM sysobjects WHERE name='Rentals' AND xtype='U'
            )
            CREATE TABLE Rentals (
                rental_id   INT IDENTITY(1,1) PRIMARY KEY,
                customer_name VARCHAR(50),
                car_model   VARCHAR(50),
                rental_fee  INT,
                rental_date VARCHAR(20),
                status      VARCHAR(20)
            )
        """)
        self.connection.commit()

    def get_cursor(self):
        return self._cursor

    def commit(self):
        self.connection.commit()

    def close(self):
        self._cursor.close()
        self.connection.close()
