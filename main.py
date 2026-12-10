# JUEGO: PIEDRA, PAPEL O TIJERA
# Proyecto integrador de Lógica de Programación

# 1. IMPORTACIÓN DE MÓDULOS

import random

def determinar_resultado(jugador, computadora):
    """Devuelve el resultado de la ronda desde el punto de vista del jugador."""
    if jugador == computadora:
        return "empate"

    if (
        (jugador == "1" and computadora == "3")
        or (jugador == "2" and computadora == "1")
        or (jugador == "3" and computadora == "2")
    ):
        return "victoria"

    return "derrota"

# 2. INICIALIZACIÓN DE VARIABLES

continuar = "s"
puntos_jugador = 0
puntos_computadora = 0
empates = 0

# Diccionario con las opciones disponibles
opciones = {"1": "Piedra", "2": "Papel", "3": "Tijera"}

# 3. PRESENTACIÓN DEL PROGRAMA

print("================================")
print("BIENVENIDO A PIEDRA, PAPEL O TIJERA")
print("================================")

# 4. BUCLE PRINCIPAL DEL JUEGO

while continuar == "s":

    print("\nSelecciona una opción:")
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")

    # Capturar la elección del jugador
    jugador = input("Ingresa tu opción: ").strip()

    # Validar la opción ingresada
    if jugador in ["1", "2", "3"]:

        # Generar la elección aleatoria de la computadora
        computadora = random.choice(["1", "2", "3"])

        print("Jugador:", opciones[jugador])
        print("Computadora:", opciones[computadora])

        # Comparar las elecciones y actualizar los contadores
                # Determinar el resultado de la ronda y actualizar el marcador
        resultado = determinar_resultado(jugador, computadora)

        if resultado == "empate":
            print("¡Empate!")
            empates += 1
        elif resultado == "victoria":
            print("¡Ganaste!")
            puntos_jugador += 1
        else:
            print("¡La computadora gana!")
            puntos_computadora += 1

        # Mostrar el marcador acumulado
        print("----------------------------")
        print("MARCADOR ACTUAL")
        print("Jugador:", puntos_jugador)
        print("Computadora:", puntos_computadora)
        print("Empates:", empates)
        print("----------------------------")

    else:
        print("Opción incorrecta.")
        continue

    # 5. VALIDACIÓN DE LA CONTINUIDAD DEL JUEGO

    continuar = input("¿Deseas jugar nuevamente? (s/n): ").strip().lower()

    # Repetir la pregunta hasta obtener una respuesta válida
    while continuar not in ["s", "n"]:
        print("Respuesta incorrecta. Ingresa s o n.")
        continuar = input("¿Deseas jugar nuevamente? (s/n): ").strip().lower()


# 6. PRESENTACIÓN DE RESULTADOS FINALES

# Calcular el total de partidas válidas
total_partidas = puntos_jugador + puntos_computadora + empates

print("\n================================")
print("RESULTADOS FINALES")
print("================================")
print("Total de partidas:", total_partidas)
print("Victorias del jugador:", puntos_jugador)
print("Victorias de la computadora:", puntos_computadora)
print("Empates:", empates)


# 7. DETERMINACIÓN DEL GANADOR GENERAL

if total_partidas == 0:
    print("No se realizaron partidas válidas.")

elif puntos_jugador > puntos_computadora:
    print("¡Eres el ganador del juego!")

elif puntos_computadora > puntos_jugador:
    print("¡La computadora es la ganadora del juego!")

else:
    print("¡El juego terminó en empate!")

print("================================")
print("¡Gracias por jugar!")