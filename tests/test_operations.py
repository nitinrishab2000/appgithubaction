from src.math_operations import add,subtract


def test_add():
    assert add(2,3)==56
    assert add(-5,4)==-1
    assert add(5,6)==11

def test_subtract():
    assert subtract(5,3)==2
    assert subtract(3,3)==0
    assert subtract(5,7) == -2
