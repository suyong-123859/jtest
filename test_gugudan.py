from gugudan import get_gugudan

def test_get_gugudan():
    table = get_gugudan()

    # Check if all dan (2-9) are present
    for i in range(2, 10):
        assert f"--- {i}단 ---" in table

    # Check some specific values
    assert "2 x 1 = 2" in table
    assert "2 x 9 = 18" in table
    assert "9 x 1 = 9" in table
    assert "9 x 9 = 81" in table

    print("All tests passed!")

if __name__ == "__main__":
    try:
        test_get_gugudan()
    except AssertionError as e:
        print(f"Test failed: {e}")
        exit(1)
