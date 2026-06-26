numero = int(input("numero = "))
for i in range(2, numero):
  if numero % i == 0:
    print("no es primo")
    break
else:
  print("es primo") 