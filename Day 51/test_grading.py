from grading import is_passing
def test_high_marks_passes():
    assert is_passing(80) == True
def test_exactly_50():
    assert is_passing(50) == True
def test_low_marks_fails():
    assert is_passing(49) == False
def test_text_marks():
    assert is_passing("abc") == False
def test_no_marks():
    assert is_passing(None) == False
# Rule : 50 or more passes, below 50 fails.
# Prediction : test_text_marks will pass.
# Prediction : test_no_marks will pass