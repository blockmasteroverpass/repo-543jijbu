"""Comprehensive tests for string_utils module (previously 29% coverage)."""

import pytest

from src.utils.string_utils import (
    camel_to_snake,
    capitalize_words,
    count_vowels,
    is_palindrome,
    reverse_string,
    snake_to_camel,
    truncate,
)


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_empty(self):
        assert capitalize_words("") == ""

    def test_type_error(self):
        with pytest.raises(TypeError):
            capitalize_words(123)


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"

    def test_type_error(self):
        with pytest.raises(TypeError):
            reverse_string(123)


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation_with_suffix(self):
        assert truncate("hello world", 8) == "hello..."

    def test_custom_suffix(self):
        assert truncate("hello world", 9, suffix="--") == "hello w--"

    def test_max_length_equals_suffix(self):
        assert truncate("hello world", 3) == "hel"

    def test_zero_length(self):
        assert truncate("hello", 0) == ""

    def test_negative_length(self):
        with pytest.raises(ValueError):
            truncate("hello", -1)

    def test_type_error(self):
        with pytest.raises(TypeError):
            truncate(123, 5)


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"

    def test_multiple_underscores(self):
        assert snake_to_camel("this_is_a_test") == "thisIsATest"

    def test_type_error(self):
        with pytest.raises(TypeError):
            snake_to_camel(123)


class TestCamelToSnake:
    def test_basic(self):
        assert camel_to_snake("helloWorld") == "hello_world"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_multiple_caps(self):
        assert camel_to_snake("thisIsATest") == "this_is_a_test"

    def test_already_lowercase(self):
        assert camel_to_snake("test") == "test"

    def test_type_error(self):
        with pytest.raises(TypeError):
            camel_to_snake(123)


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2

    def test_no_vowels(self):
        assert count_vowels("xyz") == 0

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_mixed_case(self):
        assert count_vowels("HELLO") == 2

    def test_empty(self):
        assert count_vowels("") == 0

    def test_type_error(self):
        with pytest.raises(TypeError):
            count_vowels(123)


class TestIsPalindrome:
    def test_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_case_insensitive(self):
        assert is_palindrome("Racecar") is True

    def test_with_spaces(self):
        assert is_palindrome("race car") is True

    def test_empty(self):
        assert is_palindrome("") is True

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_palindrome(123)
