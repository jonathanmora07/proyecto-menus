from clases.basicos.ejercicio1 import Recta
from clases.basicos.ejercico2 import Cordenadas

class Basicos(object):
    def  __init__(self):
        self.opcion = 0
        
    def mostrar_menu_basicos(self):
        print("1. pendiente de una recta")
        print("2. distancia entre dos puntos")
        print("3.")
        print("4. volver al menu")
        
        
    def leer_ejecutar_opcion(self):
        self.opcion =int(input("seleccionar una opcion:"))
        match self.opcion:
            case 1:
                figura = Recta(0, 0, 0, 0)
                figura.leer_datos()
                figura.calcular_pendiente()
                figura.imprimir_pendiente()
            case 2:
                puntos = Cordenadas()
                puntos.leer_datos()
                puntos.calcular_distancia()
                puntos.imprimir_distancia()
            case 3:
                pass
    def ejecutar(self):
        while self.opcion!=4:
            self.mostrar_menu_basicos()
            self.leer_ejecutar_opcion()