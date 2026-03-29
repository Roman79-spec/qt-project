from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QTableWidget, QTableWidgetItem,
                             QMessageBox, QHeaderView)
from PyQt6.QtCore import Qt

from forms.add_user_dialog import AddUserDialog
from services.user_service import UserService



class AdminWindow(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.user_service = UserService()
        
        self.setup_ui()
        self.configuration_widgets()
        self.styles()
        self.setup_layouts()
        self.connect_signals()
        self.load_users()

    def setup_ui(self):
        self.title_label = QLabel('Управление пользователями')
        
        self.table = QTableWidget()
        
        self.refresh_btn = QPushButton('Обновить')
        self.add_btn = QPushButton('Добавить пользователя')
        self.delete_btn = QPushButton('Удалить выбранного')
        self.logout_btn = QPushButton('Выйти')

    def configuration_widgets(self):
        self.setWindowTitle('Админ-панель')
        self.setMinimumSize(700, 500)
        
        self.title_label.setObjectName('admin_title')
        
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(['Логин', 'Фамилия', 'Имя', 'Отчество', 'Роль'])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

    def styles(self):
        self.setStyleSheet('''
            QWidget {
                background-color: #ede8e8;
                font-family: 'Segoe UI', sans-serif;
                font-size: 14px;
            }
            
            #admin_title {
                font-size: 24px;
                font-weight: bold;
                color: #333;
                padding: 10px;
            }
            
            QTableWidget {
                background-color: white;
                border: 1px solid #ccc;
                border-radius: 4px;
                gridline-color: #ddd;
            }
            
            QTableWidget::item {
                padding: 8px;
            }
            
            QHeaderView::section {
                background-color: #b49cf7;
                color: white;
                font-weight: bold;
                padding: 8px;
                border: none;
            }
            
            QPushButton {
                font-size: 15px;
                font-weight: bold;
                border-radius: 7px;
                padding: 8px 15px;
                background-color: #b49cf7;
                border: 1px solid #ccc;
            }
            
            QPushButton:hover {
                background-color: rgba(180, 156, 247, 90);
            }
            
            QPushButton:pressed {
                background-color: rgba(180, 156, 247, 70);
            }
            
            QPushButton#delete_btn {
                background-color: #e74c3c;
                color: white;
            }
            
            QPushButton#delete_btn:hover {
                background-color: #c0392b;
            }
            
            QPushButton#logout_btn {
                background-color: #95a5a6;
            }
            
            QPushButton#logout_btn:hover {
                background-color: #7f8c8d;
            }
        ''')
        
        self.delete_btn.setObjectName('delete_btn')
        self.logout_btn.setObjectName('logout_btn')

    def setup_layouts(self):
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(30, 30, 30, 30)
        
        main_layout.addWidget(self.title_label, alignment=Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(self.table)
        
        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.refresh_btn)
        buttons_layout.addWidget(self.add_btn)
        buttons_layout.addWidget(self.delete_btn)
        buttons_layout.addStretch()
        
        main_layout.addLayout(buttons_layout)
        main_layout.addWidget(self.logout_btn, alignment=Qt.AlignmentFlag.AlignRight)

    def connect_signals(self):
        self.refresh_btn.clicked.connect(self.load_users)
        self.add_btn.clicked.connect(self.show_add_dialog)
        self.delete_btn.clicked.connect(self.delete_selected)
        self.logout_btn.clicked.connect(self.logout)

    def load_users(self):
        users = self.user_service.get_all_users()
        self.table.setRowCount(len(users))
        
        for row, user in enumerate(users):
            self.table.setItem(row, 0, QTableWidgetItem(user['login']))
            self.table.setItem(row, 1, QTableWidgetItem(user['surname']))
            self.table.setItem(row, 2, QTableWidgetItem(user['name']))
            self.table.setItem(row, 3, QTableWidgetItem(user['middlename'] or ''))
            self.table.setItem(row, 4, QTableWidgetItem(user['role']))

    def show_add_dialog(self):
        dialog = AddUserDialog(self.user_service, self)
        if dialog.exec() == 1:
            self.load_users()

    def delete_selected(self):
        """Удаляет выбранного пользователя."""
        selected = self.table.selectedItems()
        if not selected:
            QMessageBox.warning(self, 'Ошибка', 'Выберите пользователя')
            return
        
        login = self.table.item(selected[0].row(), 0).text()
        
        if QMessageBox.question(self, 'Удаление', f'Удалить "{login}"?',
                            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No) != QMessageBox.StandardButton.Yes:
            return
        
        success, msg = self.user_service.delete_user(login)
        QMessageBox.information(self, 'Успех', msg) if success else QMessageBox.critical(self, 'Ошибка', msg)
        if success:
            self.load_users()

    def logout(self):
        self.user_service.logout()
        self.close()
        
        from forms.login_form import LoginWindow
        self.login_window = LoginWindow()
        self.login_window.show()