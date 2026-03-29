from PyQt6.QtWidgets import (QWidget, QLineEdit, QLabel, QPushButton,
                              QVBoxLayout, QMessageBox)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction, QIcon

from services.user_service import UserService

user_service = UserService()

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.user_service = UserService()
        self.setWindowTitle('Вход')
        self.setup_ui()
        self.configuration_widgets()
        self.styles()
        self.setup_layouts()
        self.connect_signals()
        

    def setup_ui(self):
        self.title_label = QLabel('Вход', self)
        self.login_label = QLabel('Логин', self)
        self.login_edit = QLineEdit(self)
        self.password_label = QLabel('Пароль', self)
        self.password_edit = QLineEdit(self)
        self.password_action = QAction(QIcon('icons/eye-fill.svg'), 'Показать пароль', self)
        self.error_label = QLabel('dfdfd', self)
        self.login_button = QPushButton('Войти', self)

    def configuration_widgets(self):
        self.title_label.setObjectName('title_label')
        self.login_label.setProperty('class', 'form-label')
        self.login_edit.setPlaceholderText('Введите логин')
        self.login_edit.setMinimumWidth(250)
        self.login_edit.setMaximumWidth(400)

        self.password_label.setProperty('class', 'form-label')
        self.password_edit.setPlaceholderText('Введите пароль')
        self.password_edit.setMinimumWidth(250)
        self.password_edit.setMaximumWidth(400)
        self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_action.setCheckable(True)
        self.password_edit.addAction(self.password_action, QLineEdit.ActionPosition.TrailingPosition)

        self.error_label.hide()

        self.login_button.setMinimumWidth(200)
        self.login_button.setMaximumWidth(300)


    def styles(self):
        self.error_label.setStyleSheet('color: red; font-size: 12px;')
        
        self.setStyleSheet('''
            QWidget {
                background-color: #ede8e8;
                font-family: 'Segoe UI', sans-serif;
                font-size: 14px;
                           }          
                        
            #title_label {
                font-size: 31px;
                font-weight: bold;
            }
                           
            [class='title_label'] {
                font-size: 15px;
            }
                                          
            QLineEdit {
                padding: 8px;
                border: 1px solid #ccc;
                border-radius: 4px;
            }
                           
            QLineEdit:focus {
                border: 1px solid black;          
                           }
            
            QPushButton {
                font-size: 17px;
                font-weight: bold;
                border-radius: 7px;
                padding: 5px;
                background-color: #b49cf7;
                border: 1px solid #ccc;        
                           }

            QPushButton:hover {
                background-color: rgba(180, 156, 247, 90);       
                           }

             QPushButton:pressed {
                background-color: rgba(180, 156, 247, 70);
                           }
        ''')

    def setup_layouts(self):
        main_vlayout = QVBoxLayout(self)
        main_vlayout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_vlayout.setSpacing(15)
        main_vlayout.setContentsMargins(30, 30, 30, 30)
        main_vlayout.addWidget(self.title_label, alignment=Qt.AlignmentFlag.AlignCenter)
        
        login_vlayout = QVBoxLayout()
        login_vlayout.setSpacing(5)
        login_vlayout.addWidget(self.login_label, alignment=Qt.AlignmentFlag.AlignLeft)
        login_vlayout.addWidget(self.login_edit)

        main_vlayout.addLayout(login_vlayout)

        password_vlayout = QVBoxLayout()
        password_vlayout.setSpacing(5)
        password_vlayout.addWidget(self.password_label, alignment=Qt.AlignmentFlag.AlignLeft)
        password_vlayout.addWidget(self.password_edit)
        password_vlayout.addWidget(self.error_label, alignment=Qt.AlignmentFlag.AlignRight)

        main_vlayout.addLayout(password_vlayout)

        main_vlayout.addWidget(self.login_button, alignment=Qt.AlignmentFlag.AlignCenter)
        main_vlayout.addStretch()
    
    def connect_signals(self):
        self.password_action.triggered.connect(self.password_visibility)
        self.login_button.clicked.connect(self.login)

    def password_visibility(self):
        if self.password_action.isChecked():
            self.password_edit.setEchoMode(QLineEdit.EchoMode.Normal)
            self.password_action.setIcon(QIcon('icons/eye-slash-fill.svg'))
        else:
            self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)
            self.password_action.setIcon(QIcon('icons/eye-fill.svg'))

    def login(self):
        login = self.login_edit.text().strip()
        password = self.password_edit.text().strip()

        user = self.user_service.authenticate(login, password)
        if user is None:
            self.error_label.setText('Неверный логин или пароль')
            self.error_label.show()
            return
        
        self.error_label.hide()
        full_name = f"{user['surname']} {user['name']}"
        QMessageBox.information(self, 'Успех',
                                f'Добро пожаловать {full_name}')
            
        self.open_main_window(user)

    def open_main_window(self, user):
        role = user['role']
        
        self.close()
        
        if role == 'admin':
            from forms.admin_window import AdminWindow
            self.main_window = AdminWindow(user)
            
            
        else:
            from forms.user_window import UserWindow
            self.main_window = UserWindow(user)
        
        self.main_window.show()