import bcrypt

def hashed_password(password: str, rounds: int = 12)-> str:
    """
    Функция хеширования пароля
    args:
        password: строка пароля
        round: количество раундов, по умолчанию 12
    Результатом является строка хешированного пароля
    """
    if not isinstance(password, str):
        raise TypeError('Пароль должен быть строкой!')
    salt = bcrypt.gensalt(rounds)
    return bcrypt.hashpw(password.encode(), salt).decode('utf-8')

def check_password(password, hashed_password):
    password = password.encode('utf-8')
    hashed_password = hashed_password.encode('utf-8')
    return bcrypt.checkpw(password, hashed_password)