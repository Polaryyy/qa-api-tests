import pytest

from main import create_reminder

def test_happy_path()   
@pytest.mark.parametrize(
        "age, expected",
        [
            (25, True),
            (18, True),
            (17, False),
            (0, False)
        ]
)

def test_user_data_age(age, expected):
    assert check_age(age) == expected



def is_valid_login(login):
    return len(login) >= 3


@pytest.mark.parametrize(
    "login, expected",
    [
        ("Anna", True),
        ("Alex", True),
        ("Al", False),
        ("A", False),
        ("", False)
    ]
)

def test_login_validate(login, expected):
    assert is_valid_login(login) == expected
