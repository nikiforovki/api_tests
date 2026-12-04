from services.user_service import UserService
from test_data.user_data import generate_user_data
from models.user_models import UserSuccess
from models.user_models import UserError


def test_successful_registration():
    user_service = UserService()
    user_data = generate_user_data()
    response = user_service.create_user(user_data)
    assert response.status_code == 200

    validate_user = UserSuccess.model_validate(response.json())
    assert validate_user.success
    act_email = validate_user.user.email
    exp_email = user_data['email']
    assert act_email == exp_email

    act_name = validate_user.user.name
    exp_name = user_data['name']
    assert act_name == exp_name


def test_duplicate_registration():
    user_service = UserService()
    user_data = generate_user_data()
    response = user_service.create_user(user_data)
    assert response.status_code == 200

    validate_user = UserSuccess.model_validate(response.json())
    assert validate_user.success
    duplicate_response = user_service.create_user(user_data)
    assert duplicate_response.status_code == 403

    validate_error = UserError.model_validate(duplicate_response.json())
    assert not validate_error.success
    assert validate_error.message == 'User already exists'


def test_registration_without_email():
    user_service = UserService()
    user_data = generate_user_data()
    del user_data['email']
    response = user_service.create_user(user_data)
    assert response.status_code == 403
    validate_error = UserError.model_validate(response.json())
    assert not validate_error.success
    assert validate_error.message == (
        'Email, password and name are required fields'
    )
