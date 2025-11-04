from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout
from PySide6.QtCore import Qt, QRect
import sys
import qdarktheme

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Exemplo PySide6 Centralizado")
        self.resize(800, 600)  # Tamanho inicial da janela

        # Widgets
        self.label = QLabel("Olá, PySide6!", self)
        self.label.setAlignment(Qt.AlignCenter)

        self.button = QPushButton("Clique aqui", self)
        self.button.clicked.connect(self.on_click)

        # Layout centralizado
        layout = QVBoxLayout()
        layout.addStretch()
        layout.addWidget(self.label, alignment=Qt.AlignCenter)
        layout.addWidget(self.button, alignment=Qt.AlignCenter)
        layout.addStretch()
        self.setLayout(layout)

        # Centraliza a janela na tela
        self.center_window()

    def center_window(self):
        """Centraliza a janela na tela principal."""
        screen = QApplication.primaryScreen().availableGeometry()
        window = self.frameGeometry()
        window.moveCenter(screen.center())
        self.move(window.topLeft())

    def on_click(self):
        self.label.setText("Botão clicado!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    qdarktheme.setup_theme(custom_colors={"primary": "#6242AD"})
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
