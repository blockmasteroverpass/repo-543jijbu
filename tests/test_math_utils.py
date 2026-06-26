"""Comprehensive tests for math_utils module (previously 35% coverage)."""

import pytest

from src.utils.math_utils import (
    clamp,
    factorial,
    fibonacci,
    gcd,
    is_prime,
    lcm,
    mean,
    median,
    standard_deviation,
)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_positive(self):
        assert factorial(5) == 120

    def test_large(self):
        assert factorial(10) == 3628800

    def test_type_error(self):
        with pytest.raises(TypeError):
            factorial(3.5)

    def test_negative(self):
        with pytest.raises(ValueError):
            factorial(-1)


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == 0

    def test_one(self):
        assert fibonacci(1) == 1

    def test_ten(self):
        assert fibonacci(10) == 55

    def test_two(self):
        assert fibonacci(2) == 1

    def test_negative(self):
        with pytest.raises(ValueError):
            fibonacci(-1)

    def test_type_error(self):
        with pytest.raises(TypeError):
            fibonacci(3.5)


class TestIsPrime:
    def test_two(self):
        assert is_prime(2) is True

    def test_three(self):
        assert is_prime(3) is True

    def test_four(self):
        assert is_prime(4) is False

    def test_large_prime(self):
        assert is_prime(97) is True

    def test_large_composite(self):
        assert is_prime(100) is False

    def test_one(self):
        assert is_prime(1) is False

    def test_zero(self):
        assert is_prime(0) is False

    def test_negative(self):
        assert is_prime(-5) is False

    def test_divisible_by_three(self):
        assert is_prime(9) is False

    def test_twenty_five(self):
        assert is_prime(25) is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_prime(3.5)


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_same(self):
        assert gcd(5, 5) == 5

    def test_one_zero(self):
        assert gcd(5, 0) == 5

    def test_negatives(self):
        assert gcd(-12, 8) == 4

    def test_type_error(self):
        with pytest.raises(TypeError):
            gcd(3.5, 2)


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_coprime(self):
        assert lcm(3, 5) == 15

    def test_one_zero(self):
        assert lcm(0, 5) == 0

    def test_both_zero(self):
        assert lcm(0, 0) == 0

    def test_same(self):
        assert lcm(7, 7) == 7

    def test_type_error(self):
        with pytest.raises(TypeError):
            lcm(3.5, 2)


class TestClamp:
    def test_within_range(self):
        assert clamp(5, 0, 10) == 5

    def test_below_min(self):
        assert clamp(-5, 0, 10) == 0

    def test_above_max(self):
        assert clamp(15, 0, 10) == 10

    def test_at_min(self):
        assert clamp(0, 0, 10) == 0

    def test_at_max(self):
        assert clamp(10, 0, 10) == 10

    def test_invalid_range(self):
        with pytest.raises(ValueError):
            clamp(5, 10, 0)


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single(self):
        assert mean([42]) == 42.0

    def test_floats(self):
        assert mean([1.5, 2.5]) == 2.0

    def test_empty(self):
        with pytest.raises(ValueError):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 3, 5]) == 3

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single(self):
        assert median([5]) == 5

    def test_unsorted(self):
        assert median([3, 1, 2]) == 2

    def test_empty(self):
        with pytest.raises(ValueError):
            median([])


class TestStandardDeviation:
    def test_uniform(self):
        assert standard_deviation([5, 5, 5]) == 0.0

    def test_basic(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert round(result, 4) == 2.0

    def test_single(self):
        assert standard_deviation([42]) == 0.0

    def test_empty(self):
        with pytest.raises(ValueError):
            standard_deviation([])
