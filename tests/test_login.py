from services.user_service import UserService
from test_data.user_data import generate_user_data
from models.user_models import UserSuccess, UserError


def test_successful_login():
    user_service = UserService()
    generate_user = generate_user_data()
    registration_response = user_service.create_user(generate_user)
    assert registration_response.status_code == 200

    validate_user = UserSuccess.model_validate(registration_response.json())
    assert validate_user.success

    login_data = {
        "email": generate_user['email'],
        "password": generate_user['password']
    }

    login_response = user_service.login_user(login_data)
    assert login_response.status_code == 200
    validate_user = UserSuccess.model_validate(login_response.json())
    assert validate_user.success
    assert validate_user.accessToken


def test_login_with_invalid_email():
    user_service = UserService()
    generate_user = generate_user_data()

    registration_response = user_service.create_user(generate_user)
    assert registration_response.status_code == 200

    validate_user = UserSuccess.model_validate(registration_response.json())
    assert validate_user.success

    invalid_user = generate_user_data()

    login_data = {
        "email": invalid_user['email'],
        "password": generate_user['password']
    }

    login_response = user_service.login_user(login_data)
    assert login_response.status_code == 401
    validate_error = UserError.model_validate(login_response.json())

    assert not validate_error.success
    assert validate_error.message == 'email or password are incorrect'


def test_login_with_invalid_password():
    user_service = UserService()
    generate_user = generate_user_data()
    registration_response = user_service.create_user(generate_user)
    assert registration_response.status_code == 200

    validate_user = UserSuccess.model_validate(registration_response.json())
    assert validate_user.success

    invalid_user = generate_user_data()
    login_data = {
        "email": generate_user['email'],
        "password": invalid_user['password']
    }
    login_response = user_service.login_user(login_data)
    assert login_response.status_code == 401

    validate_error = UserError.model_validate(login_response.json())
    assert not validate_error.success
    assert validate_error.message == 'email or password are incorrect'
