import numpy as np
import cv2
import json
import pyqtgraph as pg
from PySide6.QtWidgets import (
    QMainWindow,
    QApplication, QMainWindow, QWidget, QGridLayout, QVBoxLayout,
    QPushButton, QSlider, QLabel, QCheckBox, QFileDialog, QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction




class MainView(QMainWindow):
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ObRT - Visualizador de Imagem")
        self.resize(1000, 600)

         # ====== MENU CARREGADO DO JSON ====== #
        self.create_menus_from_json("menu_config.json")

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        grid_layout = QGridLayout(central_widget)
        self.config_widget = QWidget()
        config_layout = QVBoxLayout(self.config_widget)
        self.btn_load_image = QPushButton("Carregar Imagem")
        self.btn_load_image.clicked.connect(self.load_image)
        self.slider_contrast = QSlider(Qt.Horizontal)
        self.slider_contrast.setRange(1, 300)
        self.slider_contrast.setValue(100)
        self.slider_brightness = QSlider(Qt.Horizontal)
        self.slider_brightness.setRange(-100, 100)
        self.slider_brightness.setValue(0)
        self.checkbox_lock_aspect = QCheckBox("Bloquear proporção")
        self.checkbox_lock_aspect.setChecked(True)
        self.checkbox_lock_aspect.stateChanged.connect(self.toggle_aspect_lock)

        # Layout lateral
        config_layout.addWidget(self.btn_load_image)
        config_layout.addWidget(QLabel("Contraste"))
        config_layout.addWidget(self.slider_contrast)
        config_layout.addWidget(QLabel("Brilho"))
        config_layout.addWidget(self.slider_brightness)
        config_layout.addWidget(self.checkbox_lock_aspect)
        config_layout.addStretch()

        # Área da imagem
        self.graph_widget = self.create_pg_graphic()
        grid_layout.addWidget(self.config_widget, 0, 0)
        grid_layout.addWidget(self.graph_widget, 0, 1)
        grid_layout.setColumnStretch(0, 1)
        grid_layout.setColumnStretch(1, 4)

        # Conexões de sinal
        self.slider_contrast.valueChanged.connect(self.update_image)
        self.slider_brightness.valueChanged.connect(self.update_image)
        self.center_window()


    def create_pg_graphic(self):
        pg.setConfigOptions(imageAxisOrder="row-major")
        self.graphics_layout_widget = pg.GraphicsLayoutWidget()
        self.view_box = self.graphics_layout_widget.addViewBox(row=0, col=0)
        self.view_box.setDefaultPadding(0)
        self.view_box.setMouseEnabled(x=True, y=True)
        self.view_box.setAspectLocked(True)
        self.view_box.enableAutoRange(True)
        self.img_item = pg.ImageItem()
        self.view_box.addItem(self.img_item)
        # self.histogram = pg.HistogramLUTItem()
        # self.histogram.setImageItem(self.img_item)
        # self.histogram.setLevels(0, 255)
        # self.histogram.autoHistogramRange = False
        # self.graphics_layout_widget.addItem(self.histogram)
        return self.graphics_layout_widget
    
    def create_menus_from_json(self, json_path):
        try:
            with open(json_path, "r", encoding="utf-8") as f:
                config = json.load(f)
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Falha ao carregar o menu JSON:\n{e}")
            return

        menubar = self.menuBar()
        for menu_conf in config.get("menus", []):
            menu = menubar.addMenu(menu_conf["title"])
            for item in menu_conf.get("items", []):
                item_type = item.get("type", "action")

                if item_type == "separator":
                    menu.addSeparator()
                    continue

                action = QAction(item["label"], self)

                # Configurações adicionais
                if item.get("checkable"):
                    action.setCheckable(True)
                    action.setChecked(item.get("checked", False))

                if item.get("shortcut"):
                    action.setShortcut(item["shortcut"])

                action_name = item.get("action")
                if action_name and hasattr(self, action_name):
                    action.triggered.connect(getattr(self, action_name))

                menu.addAction(action)

    def load_image(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Selecionar Imagem",
            "",
            "Imagens (*.png *.jpg *.jpeg *.bmp *.tif *.tiff)"
        )
        if not file_path:
            return
        img = cv2.imread(file_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            QMessageBox.warning(self, "Erro", "Não foi possível carregar a imagem.")
            return
        self.original_image = img
        self.update_image()

    def update_image(self):
        if not hasattr(self, "original_image"):
            return
        contrast = self.slider_contrast.value() / 100.0
        brightness = self.slider_brightness.value()
        img = np.clip(self.original_image.astype(float) * contrast + brightness, 0, 255)
        img = np.flipud(img)
        self.img_item.setImage(img.astype(np.uint8))

    def toggle_aspect_lock(self, state):
        locked = bool(state)
        self.view_box.setAspectLocked(locked)
        if hasattr(self, "action_lock_aspect"):
            self.action_lock_aspect.setChecked(locked)
        if hasattr(self, "checkbox_lock_aspect"):
            self.checkbox_lock_aspect.setChecked(locked)

    def show_about(self):
        QMessageBox.information(
            self,
            "Sobre o ObRT",
            "Visualizador de Imagem ObRT\nVersão 1.0\nDesenvolvido em PySide6 + PyQtGraph"
        )

    def center_window(self):
        screen = QApplication.primaryScreen().availableGeometry()
        window = self.frameGeometry()
        window.moveCenter(screen.center())
        self.move(window.topLeft())

