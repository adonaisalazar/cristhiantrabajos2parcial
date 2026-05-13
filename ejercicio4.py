#Autor: Cristhian Adonai Oritz Salazar
#Grupo : Programación II
#Fecha: 20/04/2026
"""CALCULA EL NUMERO DE LAS PULSACIONES QUE UNA 
PERSONA DEBE DE TENER POR CADA 10 SEGUNDOS DE EJERCICIO SI LA FORMULA ES
NUM. PULSACIONES = (220 - EDAD) / 10"""
edad = int(input("Ingresa tu edad "))
pulsaciones = (220 - edad) / 10
print("Numero del pulsaciones por cada 10 segundo:", pulsaciones )