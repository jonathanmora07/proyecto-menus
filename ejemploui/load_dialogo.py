
from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from classes.basico.calculadora import claculadora

class DialogoSuma(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/dialogo.ui", self)
        #Enlazar evento con el botón
        self.btn_sumar.clicked.connect(self.saludar)    
        
    def calcular_suma(self):
        casio = claculadora()
        casio.numero1 = int(self.txt_numero1.text()) 
        casio.numero2 = int(self.txt_numero2.text()) 
        resultado = casio.calcularsuma()
        self.lbl_resultado.setText(f"Resultado: {casio.suma}") 