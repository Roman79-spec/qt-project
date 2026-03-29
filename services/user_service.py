import sqlite3

from database.db import get_connection
from security.hashed_password import hashed_password, check_password

class UserService:
    def __init__(self):
        self.user = None

    def authenticate(self, login: str, password: str) -> dict | None:
        if not login or not password:
            return None
        
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            SELECT login, password_hash, surname, name, middlename, role 
            FROM users 
            WHERE login = ?
        ''', (login,))

        result = cursor.fetchone()
        conn.close()

        if result is None:
            return None
        
        if not check_password(password, result[1]):
            return None
        
        self.user = {
            'login': result[0],
            'surname': result[2],
            'name': result[3],
            'middlename': result[4],
            'role': result[5]
        }

        return self.user
    
    def add_user(self, user: dict) -> tuple[bool, str]:
        required = ['login', 'password', 'surname', 'name', 'role']
        for field in required:
            if not user.get(field):
                return False, f"Поле '{field}' обязательно"
        if user['role'] not in ('admin', 'user', 'manager'):
            return False, f"Недопустимая роль: {user['role']}"
        
        login = user['login'].strip()
        surname = user['surname'].strip()
        name = user['name'].strip()
        middlename = user.get('middlename', '').strip() or None

        conn = get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO users (login, password_hash, surname, name, middlename, role)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                login,
                hashed_password(user['password']),
                surname,
                name,
                middlename,
                user['role']
            ))
            conn.commit()
            return True, "Пользователь создан"
            
        except sqlite3.IntegrityError:
            return False, "Логин уже занят"
        except Exception as e:
            return False, f"Ошибка: {e}"
        finally:
            conn.close()

    def get_all_users(self) -> list[dict]:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT login, surname, name, middlename, role FROM users')
        rows = cursor.fetchall()
        conn.close()
        
        return [
            {
                'login': r[0],
                'surname': r[1],
                'name': r[2],
                'middlename': r[3],
                'role': r[4]
            }
            for r in rows
        ]
    def delete_user(self, login: str) -> tuple[bool, str]:
        if not login:
                return False, "Укажите логин"
            

        if self.user and self.user['login'] == login:
            return False, "Нельзя удалить текущего пользователя"
            
        conn = get_connection()
        cursor = conn.cursor()
            
            
        cursor.execute('SELECT id FROM users WHERE login = ?', (login,))
        if cursor.fetchone() is None:
            conn.close()
            return False, "Пользователь не найден"
            
        cursor.execute('DELETE FROM users WHERE login = ?', (login,))
        conn.commit()
        conn.close()

        return True, "Пользователь успешно удалён"
    
    def get_current_user(self) -> dict | None:
        return self.user

    def logout(self):
        self.user = None
    
