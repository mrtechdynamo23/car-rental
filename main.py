import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from repository.rental_management import RentalManagement
from exception.rental_not_found_exception import RentalNotFoundException


def main():
    manager = RentalManagement()

    while True:
        print("\n1. Add rental")
        print("2. Update rental fee")
        print("3. Delete rental")
        print("4. View all rentals")
        print("5. Search by customer name and status")
        print("6. Filter by excluding car model and maximum rental fee")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            customer_name = input("Enter customer name: ").strip()
            car_model = input("Enter car model: ").strip()
            try:
                rental_fee = int(input("Enter rental fee: ").strip())
            except ValueError:
                print("Invalid fee. Please enter a number.")
                continue
            rental_date = input("Enter rental date (YYYY-MM-DD): ").strip()
            status = input("Enter status: ").strip()
            if manager.add_rental(customer_name, car_model, rental_fee, rental_date, status):
                print("Rental added successfully.")
            else:
                print("Failed to add rental.")

        elif choice == '2':
            try:
                rental_id = int(input("Enter rental ID: ").strip())
                rental_fee = int(input("Enter new rental fee: ").strip())
            except ValueError:
                print("Invalid input. Please enter numbers.")
                continue
            try:
                if manager.update_rental_fee(rental_id, rental_fee):
                    print("Rental fee updated successfully.")
            except RentalNotFoundException as e:
                print(e)

        elif choice == '3':
            try:
                rental_id = int(input("Enter rental ID: ").strip())
            except ValueError:
                print("Invalid ID.")
                continue
            try:
                if manager.delete_rental(rental_id):
                    print("Rental deleted successfully.")
            except RentalNotFoundException as e:
                print(e)

        elif choice == '4':
            rentals = manager.get_all_rentals()
            for rental in rentals:
                print(rental)

        elif choice == '5':
            customer_name = input("Enter customer name: ").strip()
            status = input("Enter status: ").strip()
            try:
                rentals = manager.search_by_customer_and_status(customer_name, status)
                for rental in rentals:
                    print(rental)
            except RentalNotFoundException as e:
                print(e)

        elif choice == '6':
            excluded_model = input("Enter car model to exclude: ").strip()
            try:
                max_fee = int(input("Enter maximum rental fee: ").strip())
            except ValueError:
                print("Invalid fee.")
                continue
            rentals = manager.filter_exclude_model_and_fee(excluded_model, max_fee)
            for rental in rentals:
                print(rental)

        elif choice == '7':
            print("Exiting...")
            manager.close_connection()
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
