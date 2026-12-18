import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize(
    "email",
    [
        "student@example.edu",
        "student+lab@university.edu",
        "student_name@sub.example.edu",
    ],
)
def test_valid_email_accepts_matching_spec(email):
    assert is_valid_email(email) is True


@pytest.mark.parametrize(
    "email",
    [
        "student",
        "@example.edu",
        "   @example.edu",
        "student@example",
        "student@.example.com",
        "student@example..com",
        "student@example.",
        "student@@example.edu",
        "student@example.com,other@example.com",
        "student@test.com",
    ],
)
def test_invalid_email_is_rejected(email):
    assert is_valid_email(email) is False


@pytest.mark.parametrize(
    ("password", "expected"),
    [
        ("short", "weak"),
        ("abcdefgh", "medium"),
        ("12345678", "medium"),
        ("Passw0rd", "strong"),
        ("A1234567", "strong"),
    ],
)
def test_password_strength(password, expected):
    assert password_strength(password) == expected
