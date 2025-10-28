import pytest
import json

import sys
import os

# Go one level up to root and then into tests
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from patient_validator import validate_patient_data


'''
1.create the group of test case(-m)

pytest -m "marker_name"

2.skip
3.skipif(reason = '')
4.xfail
5.custome (smoke,sanity,restesting, ad-hoc)



'''


def load_patient_data():
    with open(
            r"C:\Users\CHANDRASEKHAR\PycharmProjects\TREENETRAYoga\TREENETRACLASSNOTES\TREENETRA_AT_19\DataDrivenTesting\PytestSetUp1\MarkerUse\data\test_data_patient_validation.json") as f:
        return json.load(f)


@pytest.mark.smoke
def test_valid_patient():
    record = load_patient_data()[0]
    valid,message = validate_patient_data(record)
    assert valid
    assert message == "Valid patient record"

@pytest.mark.smoke
def test_patient_missing_name():
    record = load_patient_data()[1]
    valid , message  = validate_patient_data(record)
    assert not valid
    assert message == "Name is required"


@pytest.mark.skipif(reason='thie test case, not imp for current sprint')
def test_insurance_optional():
    record = load_patient_data()[2]
    valid,message = validate_patient_data(record)
    assert  valid

@pytest.mark.xfail
def test_f1():
    return True