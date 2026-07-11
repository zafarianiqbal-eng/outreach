import sys
import logging
from PySide6.QtWidgets import QApplication
from ui.styles import MAIN_STYLE
from ui.login_window import LoginWindow
from ui.main_window import MainWindow
from auth.gmail_auth import is_connected
from data.database import init_db

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class OutreachApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.app.setStyleSheet(MAIN_STYLE)
        
        init_db()
        
        self.login_window = None
        self.main_window = None
        
        if is_connected():
            self.show_main()
        else:
            self.show_login()
            
    def show_login(self):
        self.login_window = LoginWindow()
        self.login_window.login_successful.connect(self.on_login_success)
        self.login_window.show()
        
    def on_login_success(self):
        self.login_window.close()
        self.show_main()
        
    def show_main(self):
        self.main_window = MainWindow()
        self.main_window.show()
        
    def run(self):
        return self.app.exec()

if __name__ == "__main__":
    app = OutreachApp()
    sys.exit(app.run())
