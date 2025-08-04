import pytest

from func import es_primo

class TestEsPrimo:
    def test_prime_number_returns_true(self):
        """
        Test that the es_primo function returns True for a prime number.

        This test verifies that when the input is 7 (a known prime number),
        the es_primo function correctly identifies it as prime and returns True.
        """
        assert es_primo(7) is True

    def test_non_prime_integer_returns_false(self):
        """
        Tests that the es_primo function returns False when given a non-prime integer (e.g., 9).
        """
        assert es_primo(9) is False

    def test_two_is_prime(self):
        """
        Test that the function es_primo correctly identifies 2 as a prime number.

        Asserts:
            es_primo(2) returns True.
        """
        assert es_primo(2) is True

    def test_non_numeric_input_raises_type_error(self):
        """
        Test that passing a non-numeric input to the es_primo function raises a TypeError.

        This test verifies that the es_primo function correctly handles invalid input types
        by raising a TypeError when a string is provided instead of a numeric value.
        """
        with pytest.raises(TypeError):
            es_primo("eleven")

    def test_float_not_whole_number_raises_value_error(self):
        """
        Test that passing a non-whole float to es_primo raises a ValueError.

        This test verifies that the es_primo function correctly raises a ValueError
        when provided with a floating-point number that is not an integer, such as 7.13.
        """
        with pytest.raises(ValueError):
            es_primo(7.13)

    def test_numbers_less_than_two_return_false(self):
        """
        Tests that the es_primo function returns False for numbers less than 2.

        The test iterates over a list of numbers (0, -1, -10, 1) and asserts that
        es_primo returns False for each, verifying correct handling of non-prime inputs.
        """
        for n in [0, -1, -10, 1]:
            assert es_primo(n) is False

    def test_large_prime_number(self):
        """
        Tests the es_primo function with a large prime number (104729), which is the 10,000th prime.
        Asserts that the function correctly identifies 104729 as a prime number.
        """
        assert es_primo(104729) is True  # 10000th prime

    def test_even_numbers_greater_than_two_return_false(self):
        """
        Test that the es_primo function returns False for even numbers greater than two.

        This test iterates over a list of even numbers greater than two and asserts that
        es_primo returns False for each, verifying that the function correctly identifies
        these numbers as non-prime.
        """
        for n in [4, 6, 100, 1000]:
            assert es_primo(n) is False

    def test_one_is_not_prime(self):
        """
        Test that the es_primo function returns False when given the input 1,
        since 1 is not considered a prime number.
        """
        assert es_primo(1) is False

    def test_float_whole_number_after_rounding(self):
        """
        Tests the es_primo function with float inputs that represent whole numbers after rounding.
        Verifies that the function correctly identifies prime and non-prime numbers when provided as floats.
        """
        assert es_primo(5.00) is True
        assert es_primo(11.0) is True
        assert es_primo(10.0) is False

    def test_large_composite_number_returns_false(self):
        """
        Test that the es_primo function returns False for a large composite number.

        This test verifies that the function correctly identifies 104730, which is not a prime number,
        as composite. 104730 is the product of 2 and 52365.
        """
        assert es_primo(104730) is False  # 104730 = 2 * 52365

    def test_boolean_input_raises_type_error(self):
        """
        Test that passing boolean values to the es_primo function raises a TypeError.

        This test ensures that both True and False inputs are not accepted by es_primo,
        and that the function correctly raises a TypeError for these cases.
        """
        with pytest.raises(TypeError):
            es_primo(True)
        with pytest.raises(TypeError):
            es_primo(False)

    def test_zero_is_not_prime(self):
        """
        Test that the function es_primo returns False when given 0 as input,
        verifying that zero is correctly identified as not a prime number.
        """
        assert es_primo(0) is False

    def test_none_input_raises_type_error(self):
        """
        Test that passing None as input to the es_primo function raises a TypeError.

        This test ensures that the es_primo function properly handles invalid input types
        by raising a TypeError when None is provided as an argument.
        """
        with pytest.raises(TypeError):
            es_primo(None)

    def test_negative_float_whole_number_returns_false(self):
        """
        Test that the es_primo function returns False for negative whole numbers represented as floats.

        This test verifies that passing negative float values, which are mathematically whole numbers,
        to the es_primo function correctly results in a False output, indicating that negative numbers
        are not considered prime.
        """
        assert es_primo(-7.0) is False
        assert es_primo(-2.00) is False

    def test_float_rounds_to_less_than_two_raises_value_error(self):
        """
        Test that passing a float value which rounds to less than two to the es_primo function raises a ValueError.

        This test verifies that the es_primo function correctly handles invalid input by raising a ValueError
        when provided with float values that, when rounded, result in numbers less than two (e.g., 1.49, 0.51).
        """
        with pytest.raises(ValueError):
            es_primo(1.49)
        with pytest.raises(ValueError):
            es_primo(0.51)