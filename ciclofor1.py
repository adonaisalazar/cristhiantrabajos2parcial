#Autor: Cristhian Adonai Oritz Salazar
#Grupo : Programación II
#Fecha: 22/04/2026
"""Promedio de calificaciones"""

suma = 0
nombre = input("Ingresa el nombre ")

for c in range(1, 8):
    calif = float(input(f"calificacion {c}: "))
    suma = suma + calif

prom = suma / 7

print("alumno:", nombre)
print("promedio:", prom)