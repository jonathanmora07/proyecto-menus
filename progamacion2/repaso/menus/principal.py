from menus.basicos import Basicos

class principal(object): 
    def __init__(self):
        self.opcion = 0 
        
    def mostrar_menu(self):
        print("----Menu Principal----")
        print("1.Basicos")
        print("2. Ciclos")
        #Pendientes  de agregar opciones para cada tema
        print("5. Salir")
        
    def leer_ejecutar_opcion(self):
        self.opcion = int (input("seleccione una opcion: "))
        match self.opcion:
            case 1:
                basicos = Basicos()
                basicos.ejecutar()
                
    def ejecutar(self):
        while self.opcion != 5:
            self.mostrar_menu()
            self.leer_ejecutar_opcion()            