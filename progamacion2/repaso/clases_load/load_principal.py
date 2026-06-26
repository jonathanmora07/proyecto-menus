import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5 import uic
from clases_load.basicos.load_ejercicio1 import DialogoEjercicio1


class Principal(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/principal.ui", self)

        # Conectar el botón con una función
        self.actionEjercicio_1.triggered.connect(self.accionEjercicio1)

    def accionEjercicio1(self):
        dialogo = DialogoEjercicio1()
        dialogo.exec_()
        