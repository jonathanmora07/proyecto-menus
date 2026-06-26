nombre = input("¿Cual es tu nombre?")
genero = input("¿Cual es tu sexo?")

match genero:
  case "Hombre":
    if nombre[0] > "N":
      print("grupo A")
    else:
      print("grupo B")
  case "Mujer":
    if nombre[0] < "M":
      print("grupo A")
    else:
      print("grupo B") 