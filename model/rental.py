class Rental:
    def __init__(self, rental_id, customer_name, car_model, rental_fee, rental_date, status):
        self.rental_id = rental_id
        self.customer_name = customer_name
        self.car_model = car_model
        self.rental_fee = rental_fee
        self.rental_date = rental_date
        self.status = status

    def __str__(self):
        return f"{self.rental_id} {self.customer_name} {self.car_model} {self.rental_fee} {self.rental_date} {self.status}"
