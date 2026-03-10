import pytest
from calculator import add, subtract, multiply, divide


class TestAddition:
    def test_add_positive_numbers(self):
        assert add(5, 3) == 8
    
    def test_add_negative_numbers(self):
        assert add(-5, -3) == -8
    
    def test_add_mixed_numbers(self):
        assert add(-5, 3) == -2
    
    def test_add_floats(self):
        assert add(1.5, 2.5) == 4.0
    
    def test_add_zero(self):
        assert add(0, 5) == 5
        assert add(5, 0) == 5


class TestSubtraction:
    def test_subtract_positive_numbers(self):
        assert subtract(10, 3) == 7
    
    def test_subtract_negative_numbers(self):
        assert subtract(-10, -3) == -7
    
    def test_subtract_mixed_numbers(self):
        assert subtract(5, -3) == 8
    
    def test_subtract_floats(self):
        assert subtract(5.5, 2.5) == 3.0
    
    def test_subtract_zero(self):
        assert subtract(5, 0) == 5
        assert subtract(0, 5) == -5


class TestMultiplication:
    def test_multiply_positive_numbers(self):
        assert multiply(5, 3) == 15
    
    def test_multiply_negative_numbers(self):
        assert multiply(-5, -3) == 15
    
    def test_multiply_mixed_numbers(self):
        assert multiply(-5, 3) == -15
    
    def test_multiply_floats(self):
        assert multiply(2.5, 4) == 10.0
    
    def test_multiply_by_zero(self):
        assert multiply(5, 0) == 0
        assert multiply(0, 5) == 0


class TestDivision:
    def test_divide_positive_numbers(self):
        assert divide(10, 2) == 5
    
    def test_divide_negative_numbers(self):
        assert divide(-10, -2) == 5
    
    def test_divide_mixed_numbers(self):
        assert divide(-10, 2) == -5
    
    def test_divide_floats(self):
        assert divide(10.0, 4) == 2.5
    
    def test_divide_result_in_float(self):
        assert divide(5, 2) == 2.5
    
    def test_divide_by_zero_raises_error(self):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(5, 0)
    
    def test_divide_zero_by_number(self):
        assert divide(0, 5) == 0.0
