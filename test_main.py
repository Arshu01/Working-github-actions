from main import add, sub, multiply
def test_add():
    assert add(10, 20) == 30
def test_sub():
    assert sub(20, 10) == 10
def test_multiply():
    assert multiply(5, 4) == 100