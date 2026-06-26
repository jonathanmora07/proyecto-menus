import math
#Lectura de datos
n = int(input("n = "))

#Calculo
serie = 0
for i in range(1,n+1):
  serie += 1 / math.sqrt((2*i+1)**2)

#Mostrar resultado
print(f"serie = {serie}")
