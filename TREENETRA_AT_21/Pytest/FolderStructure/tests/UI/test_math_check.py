import pytest
from TREENETRA_AT_21.Pytest.FolderStructure.src import math_check


@pytest.mark.skip
def test_addition_pass():
    assert math_check.add(1,2) == 3

def test_factorail_check():
    assert math_check.factorial(5) == 120

import sys
@pytest.mark.skipif(sys.platform.startswith('win'),reason="skip on windows os")
def test_subtraction_pass():
    assert math_check.sub(1,-1)==2

@pytest.mark.regression
def test_divided_check():
    assert math_check.divide(1,2) == 0.5

@pytest.mark.xfail
def test_remainder_pass():
    assert math_check.divide(5,'io')


@pytest.mark.regression
@pytest.mark.smoke
def test_f1():
    pass

@pytest.mark.regression
@pytest.mark.smoke
def test_f2():
    pass

@pytest.mark.regression
@pytest.mark.sanity
def test_f3():
    pass

@pytest.mark.regression
@pytest.mark.sanity
def test_f4():
    pass

@pytest.mark.regression
def test_f5():
    pass

@pytest.mark.regression
def test_f6():
    pass
