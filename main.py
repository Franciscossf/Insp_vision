
from src.controller.main_controller import MainController
import sys
import qdarktheme
from PySide6.QtWidgets import (
    QApplication,
)


class App:
    def __init__(self,app:QApplication):
        self.app = app
        super().__init__()
        self.main_controller = MainController()
        

qss = """
    QPushButton {
        height: 20px;
    
    }
"""

if __name__ == "__main__":
    app = QApplication(sys.argv)
    qdarktheme.setup_theme(
        custom_colors={"primary": "#21C049"},
        additional_qss=qss)
    
    system = App(app=app)
    sys.exit(app.exec())
