"""Comprehensive tests for validation module (previously 13% coverage)."""

import pytest

from src.utils.validation import (
    is_strong_password,
    is_valid_email,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_url,
    sanitize_html,
    validate_range,
)


class TestIsValidEmail:
    def test_valid_simple(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_with_dots(self):
        assert is_valid_email("first.last@example.com") is True

    def test_valid_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_invalid_no_at(self):
        assert is_valid_email("userexample.com") is False

    def test_invalid_no_domain(self):
        assert is_valid_email("user@") is False

    def test_invalid_no_tld(self):
        assert is_valid_email("user@example") is False

    def test_invalid_spaces(self):
        assert is_valid_email("user @example.com") is False

    def test_empty_string(self):
        assert is_valid_email("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_email(123)


class TestIsValidUrl:
    def test_valid_http(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https(self):
        assert is_valid_url("https://example.com") is True

    def test_valid_with_path(self):
        assert is_valid_url("https://example.com/path/to/page") is True

    def test_invalid_no_protocol(self):
        assert is_valid_url("example.com") is False

    def test_invalid_ftp(self):
        assert is_valid_url("ftp://example.com") is False

    def test_empty_string(self):
        assert is_valid_url("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_url(42)


class TestIsValidIpv4:
    def test_valid_localhost(self):
        assert is_valid_ipv4("127.0.0.1") is True

    def test_valid_standard(self):
        assert is_valid_ipv4("192.168.1.1") is True

    def test_valid_max(self):
        assert is_valid_ipv4("255.255.255.255") is True

    def test_valid_zeros(self):
        assert is_valid_ipv4("0.0.0.0") is True

    def test_invalid_too_few_octets(self):
        assert is_valid_ipv4("192.168.1") is False

    def test_invalid_too_many_octets(self):
        assert is_valid_ipv4("192.168.1.1.1") is False

    def test_invalid_over_255(self):
        assert is_valid_ipv4("256.0.0.1") is False

    def test_invalid_negative(self):
        assert is_valid_ipv4("-1.0.0.1") is False

    def test_invalid_leading_zero(self):
        assert is_valid_ipv4("192.168.01.1") is False

    def test_invalid_alpha(self):
        assert is_valid_ipv4("abc.def.ghi.jkl") is False

    def test_empty_string(self):
        assert is_valid_ipv4("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_ipv4(123)


class TestIsStrongPassword:
    def test_strong(self):
        assert is_strong_password("Abcdef1!") is True

    def test_very_strong(self):
        assert is_strong_password("MyP@ssw0rd!2024") is True

    def test_too_short(self):
        assert is_strong_password("Ab1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("abcdef1!") is False

    def test_no_lowercase(self):
        assert is_strong_password("ABCDEF1!") is False

    def test_no_digit(self):
        assert is_strong_password("Abcdefg!") is False

    def test_no_special(self):
        assert is_strong_password("Abcdefg1") is False

    def test_empty(self):
        assert is_strong_password("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_strong_password(12345678)


class TestIsValidPhone:
    def test_ten_digits(self):
        assert is_valid_phone("5551234567") is True

    def test_formatted_dashes(self):
        assert is_valid_phone("555-123-4567") is True

    def test_formatted_parens(self):
        assert is_valid_phone("(555) 123-4567") is True

    def test_with_country_code_plus(self):
        assert is_valid_phone("+1 555 123 4567") is True

    def test_with_country_code_no_plus(self):
        assert is_valid_phone("15551234567") is True

    def test_too_short(self):
        assert is_valid_phone("55512345") is False

    def test_too_long(self):
        assert is_valid_phone("555123456789") is False

    def test_with_letters(self):
        assert is_valid_phone("555-abc-defg") is False

    def test_empty(self):
        assert is_valid_phone("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_phone(5551234567)


class TestSanitizeHtml:
    def test_remove_tags(self):
        assert sanitize_html("<p>Hello</p>") == "Hello"

    def test_remove_nested(self):
        assert sanitize_html("<div><span>text</span></div>") == "text"

    def test_no_tags(self):
        assert sanitize_html("plain text") == "plain text"

    def test_self_closing(self):
        assert sanitize_html("line<br/>break") == "linebreak"

    def test_empty(self):
        assert sanitize_html("") == ""

    def test_type_error(self):
        with pytest.raises(TypeError):
            sanitize_html(123)


class TestValidateRange:
    def test_within_range(self):
        assert validate_range(5, min_val=0, max_val=10) is True

    def test_at_min(self):
        assert validate_range(0, min_val=0, max_val=10) is True

    def test_at_max(self):
        assert validate_range(10, min_val=0, max_val=10) is True

    def test_below_min(self):
        assert validate_range(-1, min_val=0, max_val=10) is False

    def test_above_max(self):
        assert validate_range(11, min_val=0, max_val=10) is False

    def test_no_min(self):
        assert validate_range(5, max_val=10) is True

    def test_no_max(self):
        assert validate_range(5, min_val=0) is True

    def test_no_bounds(self):
        assert validate_range(999) is True

    def test_float_value(self):
        assert validate_range(3.14, min_val=0.0, max_val=4.0) is True

    def test_type_error(self):
        with pytest.raises(TypeError):
            validate_range("five")
