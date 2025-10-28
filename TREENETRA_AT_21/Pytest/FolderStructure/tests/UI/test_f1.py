
import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
# Construct path to 'utils' folder
src_path = os.path.join(current_dir, 'src')
# Add it to sys.path so Python can find it
sys.path.append(src_path)



from TREENETRA_AT_21.Pytest.FolderStructure.src.math_check import add

'''test case for add function'''
def test_add_positive1():
    assert add(2,3) == 5

def test_add_positive2():
    assert add(-2,-3)==-5

def test_add_positive3():
    assert add(-2,2)==1


def test_add_negetive1():
    assert add(-2,-3)!=-6

def test_add_negetive2():
    assert add(2,3)!=4

