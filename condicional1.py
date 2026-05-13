#Autor: Cristhian Adonai Oritz Salazar
#Grupo : Programación II
#Fecha: 21/04/2026
""" En una fabrica de computadoras se planea ofrecer a los clliebntes un descuento
que dependera del numero de computadoras que compre"""

precio = 11000
cantidad = int(input("¿ cuantas computadoras compras? "))
total = cantidad * precio 

if cantidad < 5:
    descuento = 0.10
elif cantidad < 10:
    descuneto = 0.20
else:
    descuento = 0.40

total_pagar = total - (total * descuento )

print("total sin descuento:", total)
print("descuento:", descuento * 100, "%" )
print("total a pagar:", total_pagar)