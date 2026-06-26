
precio_normal = 3.49

descuento = 0.60
barras = int(input("Introduce el número de barras vendidas que no son del día: "))

precio_descuento = precio_normal * descuento
precio_final_barra = precio_normal - precio_descuento
coste_total = barras * precio_final_barra

# Mostrar resultados
print("Precio habitual de una barra: {:.2f} €".format(precio_normal))
print("Descuento por barra: {:.2f} €".format(precio_descuento))
print("Coste final total: {:.2f} €".format(coste_total))