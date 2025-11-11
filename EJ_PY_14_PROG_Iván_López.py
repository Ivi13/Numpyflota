#importaciones
import numpy as np

#Definiciones
def crear_tablero():
    return np.zeros((20, 20), dtype=int)

def colocar_barco(tablero, tamaño):
    colocado = False
    while colocado == False:
        orientacion = np.random.choice(["H", "V"])
        fila = np.random.randint(0, 20)
        columna = np.random.randint(0, 20)
        if orientacion == "H" and columna + tamaño <= 20:
            libre = True
            for x in range(tamaño):
                if tablero[fila][columna + x] != 0:
                    libre = False
            if libre == True:
                for x in range(tamaño):
                    tablero[fila][columna + x] = tamaño
                colocado = True
        elif orientacion == "V" and fila + tamaño <= 20:
            libre = True
            for x in range(tamaño):
                if tablero[fila + x][columna] != 0:
                    libre = False
            if libre == True:
                for x in range(tamaño):
                    tablero[fila + x][columna] = tamaño
                colocado = True

def mostrar_tablero(tablero_jugador):
    for fila in tablero_jugador:
        linea = ""
        for valor in fila:
            linea = linea + str(valor) + " "
        print(linea)

def guardar_partida(tablero, intentos):
    f = open("partida_comenzada.txt", "w")
    for fila in tablero:
        linea = ""
        for valor in fila:
            linea = linea + str(valor) + " "
        f.write(linea + "\n")
    f.write(str(intentos) + "\n")
    f.close()
    print("Partida guardada correctamente")

def cargar_partida():
    f = open("partida_comenzada.txt", "a+")
    f.seek(0)
    lineas = f.readlines()
    f.close()
    if len(lineas) < 21:
        return None, 0
    tablero = np.zeros((20, 20), dtype=int)
    for x in range(20):
        valores = lineas[x]
        for y in range(20):
            tablero[x][y] = int(valores[y])
    intentos = int(lineas[20])
    print("Partida cargada.")
    return tablero, intentos

def borrar_partida():
    f = open("partida_comenzada.txt", "w")
    f.write("")
    f.close()

def partida_ganada(tablero):
    for x in range(20):
        for y in range(20):
            if tablero[x][y] > 0:
                return False
    return True

def jugar():
    tablero, intentos = cargar_partida()
    if tablero is None:
        tablero = crear_tablero()
        colocar_barco(tablero, 2)
        colocar_barco(tablero, 3)
        colocar_barco(tablero, 4)
        print("Nueva partida iniciada")
    tablero_jugador = np.zeros((20, 20), dtype=int)
    ganado = False
    while ganado == False:
        mostrar_tablero(tablero_jugador)
        print("Intentos:", intentos)
        fila = int(input("Introduce la fila (0-19 o 111 para menú): "))
        if fila == 111:
            print("1. Guardar partida")
            print("2. Salir")
            opcion = int(input("Opción: "))
            if opcion == 1:
                guardar_partida(tablero, intentos)
                return
            else:
                return
        columna = int(input("Introduce la columna (0-19): "))
        if fila < 0 or fila > 19 or columna < 0 or columna > 19:
            print("Coordenadas no válidas")
        else:
            if tablero[fila][columna] > 0:
                print("Tocado")
                tablero[fila][columna] = 0
                tablero_jugador[fila][columna] = 1
            else:
                print("Agua")
                tablero_jugador[fila][columna] = 2
            intentos = intentos + 1
            ganado = partida_ganada(tablero)
    print("Has hundido todos los barcos en", intentos, "intentos")
    borrar_partida()
#Programa principal
jugar()