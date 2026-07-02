from random import randrange # randrange(lista) le podemos pasar una lista de valores para que asigne uno al azar

def mostrar_tablero(tablero):

    print("+---+---+---+")
    print(f"| {tablero[0]} | {tablero[1]} | {tablero[2]} |")
    print("+---+---+---+")
    print(f"| {tablero[3]} | {tablero[4]} | {tablero[5]} |")
    print("+---+---+---+")
    print(f"| {tablero[6]} | {tablero[7]} | {tablero[8]} |")
    print("+---+---+---+")

tablero = [
    " ", " ", " ",
    " ", " ", " ",
    " ", " ", " "
]

def turno_jugador(tablero):

    while True:
        posicion = int(input("Ingrese una posición (1-9): ")) - 1 

        if posicion >= 0 and posicion <= 8:

            if tablero[posicion] == " ":

                tablero[posicion] = "X"
                
                break

            else:

                print("Casillero ocupado.")

        else:

            print("Posición inválida.")

def turno_maquina(tablero):

    while True:
        posicion = randrange(9)

        if tablero[posicion] == " ":

            tablero[posicion] = "O"
            
            break

def empate(tablero):
    return " " not in tablero

def victoria(tablero, casillero):

    if tablero[0] == tablero[1] == tablero[2] == casillero:
        return True

    if tablero[3] == tablero[4] == tablero[5] == casillero:
        return True

    if tablero[6] == tablero[7] == tablero[8] == casillero:
        return True

    if tablero[0] == tablero[3] == tablero[6] == casillero:
        return True

    if tablero[1] == tablero[4] == tablero[7] == casillero:
        return True

    if tablero[2] == tablero[5] == tablero[8] == casillero:
        return True

    if tablero[0] == tablero[4] == tablero[8] == casillero:
        return True

    if tablero[2] == tablero[4] == tablero[6] == casillero:
        return True

    return False

def jugar():
    print() # salto de linea
    tablero = [" ", " ", " ",
               " ", " ", " ",
               " ", " ", " "]
    
    while True:
        mostrar_tablero(tablero)
        print() # salto de linea
        turno_jugador(tablero)
        print() # salto de linea

        if victoria(tablero, "X"):
            mostrar_tablero(tablero)
            print() # salto de linea
            print("Siuuuu, ganaste!")
            break

        if empate(tablero):
            mostrar_tablero(tablero)
            print() # salto de linea
            print("Han empatado.")
            break

        turno_maquina(tablero)

        if victoria(tablero, "O"):
            mostrar_tablero(tablero)
            print() # salto de linea
            print("La máquina ganó.")
            break

        if empate(tablero):
            mostrar_tablero(tablero)
            print() # salto de linea
            print("Han empatado.")
            break

jugar()