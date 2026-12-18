import pytest
from converter import km_to_miles, miles_to_km, c_to_f, f_to_c
def test_miles_to_km_ten():
    assert miles_to_km(10) == pytest.approx(16.09344)
    # prediction  passed
def test_km_to_miles_ten():
    assert km_to_miles(10) == pytest.approx(6.21371)
def test_km_to_miles_zero():
    assert km_to_miles(0) == 0
def test_c_to_f_freezing():
    assert c_to_f(0) == 32
def test_f_to_c_boiling():
    assert f_to_c(212) == 100
def test_c_to_f_hot_day():
    assert c_to_f(32) == pytest.approx(89.6)
def test_f_to_c_minus_40():
    assert f_to_c(-40) == pytest.approx(-40) 
# prediction = 7 collected and 7 passed