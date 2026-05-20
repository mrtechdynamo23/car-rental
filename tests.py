import os
import sys
import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from repository.rental_management import RentalManagement
from exception.rental_not_found_exception import RentalNotFoundException


# ─── Folder / File existence tests ────────────────────────────────────────────

def test_repository_folder_exists():
    assert os.path.isdir("repository")

def test_util_folder_exists():
    assert os.path.isdir("util")

def test_exception_folder_exists():
    assert os.path.isdir("exception")

def test_rental_model_file_exists():
    assert os.path.isfile("model/rental.py"), "File 'rental.py' is missing!"

def test_rental_management_file_exists():
    assert os.path.isfile("repository/rental_management.py"), "File 'rental_management.py' is missing!"

def test_rental_exception_file_exists():
    assert os.path.isfile(
        "exception/rental_not_found_exception.py"
    ), "File 'rental_not_found_exception.py' is missing!"


# ─── Database / functional tests ──────────────────────────────────────────────

@pytest.fixture(scope="module")
def repo():
    r = RentalManagement()
    yield r
    r.close_connection()


def test_add_rental(repo):
    assert repo.add_rental("Alice", "Toyota", 200, "2024-01-01", "Active") is True


def test_update_rental_fee(repo):
    repo.add_rental("Bob", "Honda", 150, "2024-02-01", "Pending")
    rentals = repo.search_by_customer_and_status("Bob", "Pending")
    assert repo.update_rental_fee(rentals[0].rental_id, 180) is True


def test_delete_rental(repo):
    repo.add_rental("Charlie", "Ford", 250, "2024-03-01", "Completed")
    rentals = repo.search_by_customer_and_status("Charlie", "Completed")
    assert repo.delete_rental(rentals[0].rental_id) is True


def test_search_invalid(repo):
    with pytest.raises(RentalNotFoundException):
        repo.search_by_customer_and_status("InvalidCust", "None")


def test_filter_exclude_model_and_fee(repo):
    repo.add_rental("R1", "ModelX", 100, "2024-01-01", "Ok")
    repo.add_rental("R2", "ModelY", 300, "2024-01-01", "Ok")
    results = repo.filter_exclude_model_and_fee("ModelX", 300)
    assert all(r.car_model != "ModelX" for r in results)
    assert all(r.rental_fee <= 300 for r in results)
