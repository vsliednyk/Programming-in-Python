"""Shared input validation for website and API requests."""


# Validate feature_1, feature_2, and category.
# Return converted values or raise ValueError for invalid input.
def validate_data(data) -> tuple[float, float, int]:
    raise NotImplementedError


# Validate feature_1 and feature_2 for prediction.
# Return converted values or raise ValueError for invalid input.
def validate_features(data) -> tuple[float, float]:
    raise NotImplementedError