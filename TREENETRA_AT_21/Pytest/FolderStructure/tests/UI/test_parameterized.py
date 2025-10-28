import pytest
from TREENETRA_AT_21.Pytest.FolderStructure.src.math_check import add


@pytest.mark.parametrize(
    "a,b,expected",
    [(1,2,3),
     (-2,1,-1),
     (-2,-2,-4)]
)
def test_add(a,b,expected):
    assert add(a,b)==expected


# def test_add_postive_num():
#     assert add(1,2) == 3
#
# def test_add_positive_with_negetive():
#     assert add(1,-2) == -1
#
#
# def test_add_negative_num():
#     assert add(-2,-3)==-5

