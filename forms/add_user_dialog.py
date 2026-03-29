from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel,
                             QLineEdit, QPushButton, QComboBox, QMessageBox)
from PyQt6.QtCore import Qt


class AddUserDialog(QDialog):
    def __init__(self, user_service, parent=None):
        super().__init__(parent)
        self.user_service = user_service
        
        self.setup_ui()
        self.configuration_widgets()
        self.styles()
        self.setup_layouts()
        self.connect_signals()

    def setup_ui(self):
        self.title_label = QLabel('Новый пользователь')
        
        self.login_label = QLabel('Логин')
        self.login_edit = QLineEdit()
        
        self.password_label = QLabel('Пароль')
        self.password_edit = QLineEdit()
        
        self.surname_label = QLabel('Фамилия')
        self.surname_edit = QLineEdit()
        
        self.name_label = QLabel('Имя')
        self.name_edit = QLineEdit()
        
        self.middlename_label = QLabel('Отчество')
        self.middlename_edit = QLineEdit()
        
        self.role_label = QLabel('Роль')
        self.role_combo = QComboBox()
        
        self.save_btn = QPushButton('Сохранить')
        self.cancel_btn = QPushButton('Отмена')

    def configuration_widgets(self):
        self.setWindowTitle('Добавить пользователя')
        self.setMinimumWidth(350)
        
        self.title_label.setObjectName('dialog_title')
        
        for label in [self.login_label, self.password_label, self.surname_label,
                      self.name_label, self.middlename_label, self.role_label]:
            label.setProperty('class', 'form-label')
        
        self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)
        
        self.role_combo.addItems(['admin', 'user'])
        self.role_combo.setCurrentText('user')

    def styles(self):
        self.setStyleSheet('''
            QDialog {
                background-color: #ede8e8;
                font-family: 'Segoe UI', sans-serif;
                font-size: 14px;
            }
            
            #dialog_title {
                font-size: 24px;
                font-weight: bold;
                color: #333;
            }
            
            [class='form-label'] {
                font-size: 14px;
                color: #555;
                margin-top: 10px;
            }
            
            QLineEdit {
                padding: 8px;
                border: 1px solid #ccc;
                border-radius: 4px;
                background-color: white;
            }
            
            QLineEdit:focus {
                border: 1px solid #b49cf7;
            }
            
            QComboBox {
                padding: 8px;
                border: 1px solid #ccc;
                border-radius: 4px;
                background-color: white;
                min-width: 150px;
            }
            
            QComboBox:focus {
                border: 1px solid #b49cf7;
            }
            
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
            
            QComboBox QAbstractItemView {
                background-color: white;
                border: 1px solid #ccc;
                selection-background-color: #b49cf7;
            }
            
            QPushButton {
                font-size: 15px;
                font-weight: bold;
                border-radius: 7px;
                padding: 8px 15px;
                background-color: #b49cf7;
                border: 1px solid #ccc;
                min-width: 100px;
            }
            
            QPushButton:hover {
                background-color: rgba(180, 156, 247, 90);
            }
            
            QPushButton:pressed {
                background-color: rgba(180, 156, 247, 70);
            }
            
            QPushButton#cancel_btn {
                background-color: #ccc;
            }
            
            QPushButton#cancel_btn:hover {
                background-color: #bbb;
            }
        ''')
        
        self.cancel_btn.setObjectName('cancel_btn')

    def setup_layouts(self):
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(5)
        main_layout.setContentsMargins(30, 30, 30, 30)
        
        main_layout.addWidget(self.title_label, alignment=Qt.AlignmentFlag.AlignCenter)
        
        main_layout.addWidget(self.login_label)
        main_layout.addWidget(self.login_edit)
        
        main_layout.addWidget(self.password_label)
        main_layout.addWidget(self.password_edit)
        
        main_layout.addWidget(self.surname_label)
        main_layout.addWidget(self.surname_edit)
        
        main_layout.addWidget(self.name_label)
        main_layout.addWidget(self.name_edit)
        
        main_layout.addWidget(self.middlename_label)
        main_layout.addWidget(self.middlename_edit)
        
        main_layout.addWidget(self.role_label)
        main_layout.addWidget(self.role_combo)
        
        buttons_layout = QHBoxLayout()
        buttons_layout.addStretch()
        buttons_layout.addWidget(self.save_btn)
        buttons_layout.addWidget(self.cancel_btn)
        
        main_layout.addLayout(buttons_layout)

    def connect_signals(self):
        self.save_btn.clicked.connect(self.save_user)
        self.cancel_btn.clicked.connect(self.reject)

    def save_user(self):
        user = {
            'login': self.login_edit.text().strip(),
            'password': self.password_edit.text(),
            'surname': self.surname_edit.text().strip(),
            'name': self.name_edit.text().strip(),
            'middlename': self.middlename_edit.text().strip(),
            'role': self.role_combo.currentText()
        }
        
        success, msg = self.user_service.add_user(user)
        
        if success:
            QMessageBox.information(self, 'Успех', msg)
            self.accept()
        else:
            QMessageBox.warning(self, 'Ошибка', msg)