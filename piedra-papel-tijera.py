# Piedra, Papel o Tijera - Version final
import random

# tupla con las jugadas
JUGADAS = ("Piedra", "Papel", "Tijera")

# diccionario: cada jugada le gana a la que tiene al lado
REGLAS = {"Piedra": "Tijera", "Papel": "Piedra", "Tijera": "Papel"}


def leer_opcion():
    # devuelve la opcion si es valida, o -1 si hay error
    entrada = input("Elige una opcion: ")
    if not entrada.isdigit() or int(entrada) > 3:
        print("Error: opcion no valida\n")
        return -1
    return int(entrada)


def comparar(jugador, pc):
    # devuelve quien gano: "jugador", "pc" o "empate"
    if jugador == pc:
        return "empate"
    elif REGLAS[jugador] == pc:
        return "jugador"
    return "pc"


def mostrar_marcador(marcador):
    print("Jugador:", marcador["jugador"], "| PC:", marcador["pc"],
          "| Empates:", marcador["empate"], "\n")


def main():
    marcador = {"jugador": 0, "pc": 0, "empate": 0}
    historial = []  # lista con lo que paso en cada ronda
    opcion = -1

    # se repite hasta que el usuario escriba 0
    while opcion != 0:
        print("1. Piedra | 2. Papel | 3. Tijera | 0. Salir")
        opcion = leer_opcion()

        if opcion == -1:
            continue
        if opcion == 0:
            break

        jugada = JUGADAS[opcion - 1]
        jugada_pc = random.choice(JUGADAS)
        print("\nTu elegiste:", jugada, "| La PC eligio:", jugada_pc)

        resultado = comparar(jugada, jugada_pc)
        print("Resultado:", resultado)

        marcador[resultado] += 1
        historial.append(jugada + " vs " + jugada_pc + " -> " + resultado)
        mostrar_marcador(marcador)

    # al salir se muestra todo
    print("\n=== FIN DEL JUEGO ===")
    mostrar_marcador(marcador)

    print("Historial:")
    for i in range(len(historial)):
        print("Ronda", i + 1, ":", historial[i])

    if marcador["jugador"] > marcador["pc"]:
        print("\nGanaste la partida!")
    elif marcador["pc"] > marcador["jugador"]:
        print("\nLa PC gano la partida")
    else:
        print("\nLa partida quedo empatada")


main()