import random

print("================================")
print("BIENVENIDO A PIEDRA, PAPEL O TIJERA")
print("================================")

print("1. Piedra")
print("2. Papel")
print("3. Tijera")

# Elección del jugador
jugador = input("Ingresa tu opción: ")

# Validación de la opción
if jugador in ["1", "2", "3"]:

    opciones = {"1": "Piedra", "2": "Papel", "3": "Tijera"}

    # Elección aleatoria de la computadora
    computadora = random.choice(["1", "2", "3"])

    print("Jugador:", opciones[jugador])
    print("Computadora:", opciones[computadora])

    # Determinar el ganador
    if jugador == computadora:
        print("¡Empate!")

    elif (jugador == "1" and computadora == "3") or \
         (jugador == "2" and computadora == "1") or \
         (jugador == "3" and computadora == "2"):
        print("¡Ganaste!")

    else:
        print("¡Perdiste!")

else:
    print("Opción incorrecta.")
