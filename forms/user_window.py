from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt6.QtCore import Qt
from datetime import datetime


class UserWindow(QWidget):
    def __init__(self, user: str):
        super().__init__()
        self.full_name = f"{user.get('surname', '')} {user.get('name', '')} {user.get('middlename', '')}".strip()
        self.user = user
        self.setWindowTitle('Личный кабинет')
        self.setup_ui()
        self.configuration_widgets()
        self.styles()
        self.setup_layouts()
        self.connect_signals()

    def setup_ui(self):
        hour = datetime.now().hour
        if 5 <= hour < 12:
            greeting = "Доброе утро"
        elif 12 <= hour < 18:
            greeting = "Добрый день"
        elif 18 <= hour < 23:
            greeting = "Добрый вечер"
        else:
            greeting = "Доброй ночи"
        
        self.greeting_label = QLabel(greeting)
        self.name_label = QLabel(self.full_name)
        self.logout_btn = QPushButton('Выйти')

    def configuration_widgets(self):
        
        self.greeting_label.setObjectName('greeting_label')
        self.name_label.setObjectName('name_label')

    def styles(self):
        self.setStyleSheet('''
            QWidget {
                background-color: #ede8e8;
                font-family: 'Segoe UI', sans-serif;
                font-size: 14px;
            }
            
            #greeting_label {
                font-size: 18px;
                color: #666;
                padding: 5px;
            }
            
            #name_label {
                font-size: 28px;
                font-weight: bold;
                color: #333;
                padding: 10px;
            }
            
            QPushButton {
                font-size: 15px;
                font-weight: bold;
                border-radius: 7px;
                padding: 10px 20px;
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
        """Компоновка."""
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(40, 50, 40, 40)
        
        main_layout.addWidget(self.greeting_label, alignment=Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(self.name_label, alignment=Qt.AlignmentFlag.AlignCenter)
        main_layout.addStretch()
        main_layout.addWidget(self.logout_btn, alignment=Qt.AlignmentFlag.AlignCenter)

    def connect_signals(self):
        """Подключение сигналов."""
        self.logout_btn.clicked.connect(self.close)

    def logout(self):
        self.close()

        from forms.login_form import LoginWindow
        self.login_window = LoginWindow()
        self.login_window.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.login_window.show()