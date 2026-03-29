import sys

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt

from forms.login_form import LoginWindow

if __name__ == '__main__':
    app = QApplication(sys.argv)
    login_window = LoginWindow()
    login_window.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
    login_window.show()
    app.exit(app.exec())