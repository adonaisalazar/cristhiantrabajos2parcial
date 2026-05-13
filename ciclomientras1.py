#Autor: Cristhian Adonai Oritz Salazar
#Grupo : Programación II
#Fecha: 20/04/2026
"""salario""2"""

n = int(input("numero de obrero "))
i = 1
while True:
    if i > n :
        break

    horas = int(input("Ingresa las horas trabajadas "))
    if horas <= 40:
        salario = horas * 20
    else:
        salario = (40 * 20) + (horas - 40) * 25

    print("salario:", salario)
    i += 1 