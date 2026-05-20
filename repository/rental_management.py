import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from util.db_util import DBConnection
from model.rental import Rental
from exception.rental_not_found_exception import RentalNotFoundException


class RentalManagement:
    def __init__(self):
        self.db = DBConnection()
        self.cursor = self.db.get_cursor()

    def add_rental(self, customer_name, car_model, rental_fee, rental_date, status):
        try:
            self.cursor.execute(
                "INSERT INTO Rentals (customer_name, car_model, rental_fee, rental_date, status) "
                "VALUES (?, ?, ?, ?, ?)",
                (customer_name, car_model, rental_fee, rental_date, status)
            )
            self.db.commit()
            return True
        except Exception:
            return False

    def update_rental_fee(self, rental_id, rental_fee):
        self.cursor.execute(
            "UPDATE Rentals SET rental_fee = ? WHERE rental_id = ?",
            (rental_fee, rental_id)
        )
        if self.cursor.rowcount == 0:
            raise RentalNotFoundException()
        self.db.commit()
        return True

    def delete_rental(self, rental_id):
        self.cursor.execute(
            "DELETE FROM Rentals WHERE rental_id = ?",
            (rental_id,)
        )
        if self.cursor.rowcount == 0:
            raise RentalNotFoundException()
        self.db.commit()
        return True

    def get_all_rentals(self):
        self.cursor.execute("SELECT * FROM Rentals")
        rows = self.cursor.fetchall()
        return [Rental(row[0], row[1], row[2], row[3], row[4], row[5]) for row in rows]

    def search_by_customer_and_status(self, customer_name, status):
        self.cursor.execute(
            "SELECT * FROM Rentals WHERE customer_name = ? AND status = ?",
            (customer_name, status)
        )
        rows = self.cursor.fetchall()
        if not rows:
            raise RentalNotFoundException()
        return [Rental(row[0], row[1], row[2], row[3], row[4], row[5]) for row in rows]

    def filter_exclude_model_and_fee(self, excluded_model, max_fee):
        self.cursor.execute(
            "SELECT * FROM Rentals WHERE car_model != ? AND rental_fee <= ?",
            (excluded_model, max_fee)
        )
        rows = self.cursor.fetchall()
        return [Rental(row[0], row[1], row[2], row[3], row[4], row[5]) for row in rows]

    def close_connection(self):
        self.db.close()
