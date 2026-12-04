"""Database model and shared CRUD operations using SQLAlchemy ORM."""


# Data structure shared between the website, API, and ML modules
class DataPoint:
    id: int
    feature_1: float
    feature_2: float
    category: int


# Return all records ordered by ID
def get_all_points() -> list[DataPoint]:
    raise NotImplementedError


# Add a new record and return its generated ID
def add_point(feature_1: float, feature_2: float, category: int) -> int:
    raise NotImplementedError


# Delete a record by ID; return False if it does not exist
def delete_point(record_id: int) -> bool:
    raise NotImplementedError