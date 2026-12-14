import random


def menu():
    print("\n===== JUEGO DEL AHORCADO =====")
    print("1. Jugar")
    print("2. Salir")
    opcion = input("Elige una opción: ")
    return opcion


def seleccionar_palabra(palabras):
    return random.choice(palabras)


def mostrar_palabra(palabra, letras_adivinadas):
    progreso = ""

    for letra in palabra:
        if letra in letras_adivinadas:
            progreso += letra + " "
        else:
            progreso += "_ "

    return progreso


def verificar_letra(letra, palabra):
    return letra in palabra


def ha_ganado(palabra, letras_adivinadas):
    return all(letra in letras_adivinadas for letra in palabra)


def mostrar_resultado(intentos, palabra):
    if intentos > 0:
        print("¡FELICIDADES! Has ganado.")
    else:
        print("Has perdido. La palabra era:", palabra)
