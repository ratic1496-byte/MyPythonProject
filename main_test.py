from main import my_max

def test_max_if_a_greater_than_b():
    actual = my_max(5, 3)
    expected = 5
    assert actual == expected