import pytest
from calculator import calculate_simple_interest, calculate_compound_interest, calculate_tax


class TestCalculateSimpleInterest:
    def test_1(self):
        assert calculate_simple_interest(1000, 5, 2) == 100.0
    
    def test_2(self):
        assert calculate_simple_interest(500, 10, 3) == 150.0
    
    def test_3(self):
        assert calculate_simple_interest(0, 5, 2) == 0.0
    
    def test_4(self):
        assert calculate_simple_interest(1000, 0, 2) == 0.0
    
    def test_5(self):
        assert calculate_simple_interest(1000, 5, 0) == 0.0
    
    def test_6(self):
        with pytest.raises(ValueError):
            calculate_simple_interest(-1000, 5, 2)
    
    def test_7(self):
        with pytest.raises(ValueError):
            calculate_simple_interest(1000, -5, 2)
    
    def test_8(self):
        with pytest.raises(ValueError):
            calculate_simple_interest(1000, 5, -2)


class TestCalculateCompoundInterest:
    def test_1(self):
        assert round(calculate_compound_interest(1000, 5, 2), 2) == 1102.50
    
    def test_2(self):
        assert round(calculate_compound_interest(500, 10, 3, 12), 2) == 674.09
    
    def test_3(self):
        assert calculate_compound_interest(0, 5, 2) == 0.0
    
    def test_4(self):
        assert calculate_compound_interest(1000, 0, 2) == 1000.0
    
    def test_5(self):
        assert calculate_compound_interest(1000, 5, 0) == 1000.0
    
    def test_6(self):
        with pytest.raises(ValueError):
            calculate_compound_interest(-1000, 5, 2)
    
    def test_7(self):
        with pytest.raises(ValueError):
            calculate_compound_interest(1000, -5, 2)
    
    def test_8(self):
        with pytest.raises(ValueError):
            calculate_compound_interest(1000, 5, -2)
    
    def test_9(self):
        with pytest.raises(ValueError):
            calculate_compound_interest(1000, 5, 2, n=-1)
    
    def test_10(self):
        with pytest.raises(ValueError):
            calculate_compound_interest(1000, 5, 2, n=0)
    
    def test_11(self):
        with pytest.raises(ValueError):
            calculate_compound_interest(1000, 5, 2, n=1.5)


class TestCalculateTax:
    def test_1(self):
        assert calculate_tax(1000, 20) == 200.0
    
    def test_2(self):
        assert calculate_tax(500, 15) == 75.0
    
    def test_3(self):
        assert calculate_tax(0, 20) == 0.0
    
    def test_4(self):
        assert calculate_tax(1000, 0) == 0.0
    
    def test_5(self):
        with pytest.raises(ValueError):
            calculate_tax(1000, -5)
    
    def test_6(self):
        with pytest.raises(ValueError):
            calculate_tax(1000, 110)
    
    def test_7(self):
        with pytest.raises(ValueError):
            calculate_tax(-1000, 20)