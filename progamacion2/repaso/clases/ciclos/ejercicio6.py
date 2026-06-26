import math
class sumatorias(object):
  def __init__(self, n):
    self.n = n
    self.serie = 0

  def LeerDatos(self):
    self.n = int(input("n = "))

  def CalcularSerie(self):
    self.serie = 0
    for k in range(1,self.n+1):
      self.serie += (1/math.e)**k
      self.serie = self.serie / 3

  def MostrarSerie(self):
    print(f"serie = {self.serie}")

#Bloque principal
sumatorias_obj = sumatorias(0)
sumatorias_obj.LeerDatos()
sumatorias_obj.CalcularSerie()
sumatorias_obj.MostrarSerie()
