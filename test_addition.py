from addition import add_two

def test_add():
    assert add_two(2, 3) == 5
    assert add_two(-10, 4) == -6
    assert add_two(0, 0) == 0