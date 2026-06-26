inversion = float(input("inversion = "))
interes = float(input("interes = "))
años = int(input("años = "))
for i in range(años):
  inversion *= 1 + interes / 100

  for i in range(años):
    print(f"año {i+1}: {inversion}")
    capital = inversion - inversion
  print(f"capital = {capital}")
 