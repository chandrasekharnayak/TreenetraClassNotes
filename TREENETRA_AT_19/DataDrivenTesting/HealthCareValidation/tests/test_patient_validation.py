import pytest
import json
from src.patient_validator import validate_patient_record

# Load test data from JSON
def load_test_data(file_path):
    with open(file_path) as f:
        return json.load(f)

# Positive test cases
@pytest.mark.parametrize("patient", load_test_data("data/patient_positive.json"))
def test_validate_patient_positive(patient):
    is_valid, message = validate_patient_record(patient)
    assert is_valid, f"Expected valid, but got: {message}"

# Negative test cases
@pytest.mark.parametrize("patient", load_test_data("data/patient_negative.json"))
def test_validate_patient_negative(patient):
    is_valid, message = validate_patient_record(patient)
    assert not is_valid, f"Expected invalid, but got: {message}"
