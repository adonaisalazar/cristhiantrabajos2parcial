#Autor: Cristhian Adonai Oritz Salazar
#Grupo : Programación II
#Fecha:21/04/2026
""" promocion de llantas"""
cantidad = int(input("¿ Cuantas llantas compras ? "))

if cantidad < 5 :
    precio = 300
elif cantidad <= 10:
    precio = 250
else:
    precio = 200

total = cantidad * precio

print("precio por llanta:", precio)
print("total a pagar:", total)
       