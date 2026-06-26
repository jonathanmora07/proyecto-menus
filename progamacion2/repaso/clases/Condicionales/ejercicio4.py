import math
class circunferencia:
  def __init__(self, x_centro, y_centro, radio):
    self.x_centro = x_centro
    self.y_centro = y_centro
    self.radio = radio

  def leer_datos(self):
    self.x1_centro = int(input("x centro: "))
    self.y1_centro = int(input("y centro: "))
    self.radio = int(input("radio: "))
    self.x2_punto = int(input("x punto: "))
    self.y2_punto = int(input("y punto: "))

  def calcular_distancia(self):
    return math.sqrt((self.x_punto - self.x_centro)**2 + (self.y_punto - self.y_centro)**2)
    def imprimir_resultado(self):
      if self.calcular_distancia() < self.radio:
        print("El punto está dentro de la circunferencia")
        if self.calcular_distancia() > self.radio:
          print("El punto está fuera de la circunferencia")
        else:
          print("El punto está sobre la circunferencia")
# Bloque Principal
  circunferencia = circunferencia(0, 0, 0)
  circunferencia.leer_datos()
  circunferencia.calcular_distancia()
  circunferencia.imprimir_resultado()
