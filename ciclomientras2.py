#Autor: Cristhian Adonai Oritz Salazar
#Grupo : Programación II
#Fecha: 20/04/2026

#interes compuesto 12 meses

dinero = float(input("Ingresa el dinero "))
mes = 1
while True:
    if mes > 12:
        break
    dinero += dinero * 0.02
    mes += 1
    print("Dinero al año:", dinero)