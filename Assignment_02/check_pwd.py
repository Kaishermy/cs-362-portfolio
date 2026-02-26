def check_pwd(pwd):
    if len(pwd) == 0:
        return False
    if len(pwd) < 8 or len(pwd) > 20:
        return False
    if not any(char.islower() for char in pwd):
        return False
    if not any(char.isupper() for char in pwd):
        return False
    if not any(char.isdigit() for char in pwd):
        return False
    if not any(char in '~`!@#$%^&*()_+-=' for char in pwd):
        return False
    return True
