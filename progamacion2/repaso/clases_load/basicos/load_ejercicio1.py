import sys
from PyQt5.QtWidgets import QApplication, QDialog
from PyQt5 import uic


class DialogoEjercicio1(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/basicos/ejercicio1.ui", self)

        # Conectar el botón con una función
        self.btn_cerrar.clicked.connect(self.accionCerrar)

    def accionCerrar(self):
        self.close()