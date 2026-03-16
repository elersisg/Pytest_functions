# Test for each function in db.py

import pytest
from files.db import Database

@pytest.fixture
def db():
    "Provides a new instance of the db class and cleans up after each test."
    database = Database()
    yield database
    database.data.clear()

def test_add_user(db):
    db.add_user(1, "Alice")
    assert db.get_user(1) == "Alice"

def test_add_duplicate_user(db):
    db.add_user(1, "Alice")
    with pytest.raises(ValueError, match="User with that name already exists"):
        db.add_user(1, "Alice")
        
def test_delete_user(db):
    db.add_user(2, "John")
    db.delete_user(2)
    assert db.get_user(2) == None