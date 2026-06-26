ahorro = float(input("¿Cantidad de ahorro"))
tiempo = int(input("¿Ahorro"))

for i in range(tiempo):
  ahorro += ahorro*0.04

  final = round(ahorro, 2)
  print(f"El ahorro final es: {final}")  