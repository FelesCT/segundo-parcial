from Funciones import *
import os

ruta_juego = "Juego_Pygame"

os.chdir(ruta_juego)

lista_preguntas = leer_csv("preguntas.csv")

while True:
    print("=== MENÚ PRINCIPAL ===")
    print("1 - Jugar una ronda")
    print("2 - Jugar varias rondas")
    print("3 - Salir")

    entrada = input("Elige una opción (1-3): ")

    if validar_numero_entero(entrada):
        opcion = int(entrada)

        if opcion == 1:
            jugar_ronda(lista_preguntas)

        elif opcion == 2:
            rondas = input("¿Cuántas rondas quieres jugar?: ")
            if validar_numero_entero(rondas):
                cantidad = int(rondas)
                if cantidad > 0:
                    jugar_varias_rondas(lista_preguntas, cantidad)
                else:
                    print("Debes ingresar un número positivo.")
            else:
                print("Entrada inválida. Debes ingresar un número entero positivo.")

        elif opcion == 3:
            print("Gracias por jugar. ¡Hasta luego!")
            break

        else:
            print("Opción fuera de rango. Intenta nuevamente.")
    else:
        print("Entrada inválida. Debes ingresar un número entero positivo.")