class RentalNotFoundException(Exception):
    def __init__(self):
        super().__init__("Rental not found. Please check the rental ID, customer name, or status.")
