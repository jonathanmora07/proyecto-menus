import math 
class distribucion_normal:

  def __init__(self, x, mu, sigma):
    self.x = x
    self.mu = mu
    self.sigma = sigma

  def leer_datos(self):
    self.x = int(input("x = "))
    self.mu = int(input("mu = "))
    self.sigma = int(input("sigma = "))

  def calcular_fx(self):
    return 1 / (math.sqrt(2 * math.pi * self.sigma)) * math.exp((1 / 2) * ((self.x - self.mu) / self.sigma) ** 2)
    

  def imprimir_fx(self):
    print(f"fx = {self.calcular_fx()}")
    
# Bloque Principal
distribucion_normal = distribucion_normal(0, 0, 0)
distribucion_normal.leer_datos()
distribucion_normal.calcular_fx()
distribucion_normal.imprimir_fx()