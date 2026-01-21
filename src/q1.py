"""
Please implement these stub functions to match the documentation.
Make sure to implement tests in the tests directory.
"""
def validate_password(password: str) -> bool:
    """Determines whether a password meets the requirements. If any requirements
    are not met, prints which requirements were not met.

    Requirements:
    1. Password must be at least 8 characters long
    2. Password must contain at least one uppercase letter
    3. Password must contain at least one lowercase letter
    4. Password must contain at least one digit
    5. Password must contain at least one special character (!@#$%^&*)

    
    Parameters
    ----------
    password : str
        The password to validate
    
    Returns
    -------
    bool
        True if the password is valid, and false otherwise
    """
    unmet_requirements = []

    if len(password) < 8:
        unmet_requirements.append(
            "Password must be at least 8 characters long"
        )

    if not any(char.isupper() for char in password):
        unmet_requirements.append(
            "Password must contain at least one uppercase letter"
        )

    if not any(char.islower() for char in password):
        unmet_requirements.append(
            "Password must contain at least one lowercase letter"
        )

    if not any(char.isdigit() for char in password):
        unmet_requirements.append(
            "Password must contain at least one digit"
        )

    special_characters = "!@#$%^&*"
    if not any(char in special_characters for char in password):
        unmet_requirements.append(
            "Password must contain at least one special character (!@#$%^&*)"
        )

    if unmet_requirements:
        for requirement in unmet_requirements:
            print(requirement)
        return False

    return True
