import time
import heapq
import random
from collections import deque


# ==============================
# ESTADO OBJETIVO
# ==============================


OBJETIVO = "ABCDEFGHIJKLMNOP"


# ==============================
# MEZCLA CONTROLADA
# ==============================


def mezclar(estado, pasos=3):  # reducido para evitar explosión
    actual = estado
    for _ in range(pasos):
        mov = random.choice(MOVIMIENTOS)
        actual = mov(actual)
    return actual


# ==============================
# MOVIMIENTOS (ROTACIONES REALES)
# ==============================


def rotar_derecha(s, idx):
    s = list(s)
    temp = s[idx[-1]]
    for i in reversed(range(1, len(idx))):
        s[idx[i]] = s[idx[i-1]]
    s[idx[0]] = temp
    return "".join(s)


def rotar_izquierda(s, idx):
    s = list(s)
    temp = s[idx[0]]
    for i in range(len(idx)-1):
        s[idx[i]] = s[idx[i+1]]
    s[idx[-1]] = temp
    return "".join(s)


def move_R(s): return rotar_derecha(s, [1,5,9,13])
def move_L(s): return rotar_izquierda(s, [2,6,10,14])
def move_U(s): return rotar_derecha(s, [0,1,2,3])
def move_D(s): return rotar_izquierda(s, [4,5,6,7])
def move_F(s): return rotar_derecha(s, [8,9,10,11])
def move_B(s): return rotar_izquierda(s, [12,13,14,15])


MOVIMIENTOS = [move_R, move_L, move_U, move_D, move_F, move_B]


# ==============================
# HEURÍSTICA
# ==============================


def heuristica(estado):
    return sum(1 for i in range(len(estado)) if estado[i] != OBJETIVO[i])


# ==============================
# DFS CON LÍMITE
# ==============================


def dfs(inicial, limite=6):
    inicio = time.time()
    stack = [(inicial, [], 0)]
    visitados = set()
    nodos = 0


    while stack:
        estado, camino, prof = stack.pop()
        nodos += 1


        if estado == OBJETIVO:
            return camino, nodos, time.time() - inicio


        if prof < limite and estado not in visitados:
            visitados.add(estado)
            for mov in MOVIMIENTOS:
                stack.append((mov(estado), camino + [mov.__name__], prof + 1))


    return None, nodos, time.time() - inicio


# ==============================
# BFS CONTROLADO
# ==============================


def bfs(inicial, limite_nodos=20000):
    inicio = time.time()
    cola = deque([(inicial, [])])
    visitados = set()
    nodos = 0


    while cola:
        estado, camino = cola.popleft()
        nodos += 1


        if nodos > limite_nodos:
            return None, nodos, time.time() - inicio


        if estado == OBJETIVO:
            return camino, nodos, time.time() - inicio


        if estado not in visitados:
            visitados.add(estado)
            for mov in MOVIMIENTOS:
                cola.append((mov(estado), camino + [mov.__name__]))


    return None, nodos, time.time() - inicio


# ==============================
# DIJKSTRA
# ==============================


def dijkstra(inicial):
    inicio = time.time()
    heap = [(0, inicial, [])]
    visitados = set()
    nodos = 0


    while heap:
        costo, estado, camino = heapq.heappop(heap)
        nodos += 1


        if estado == OBJETIVO:
            return camino, nodos, time.time() - inicio


        if estado not in visitados:
            visitados.add(estado)
            for mov in MOVIMIENTOS:
                heapq.heappush(heap, (costo + 1, mov(estado), camino + [mov.__name__]))


    return None, nodos, time.time() - inicio


# ==============================
# GREEDY
# ==============================


def greedy(inicial):
    inicio = time.time()
    heap = [(heuristica(inicial), inicial, [])]
    visitados = set()
    nodos = 0


    while heap:
        h, estado, camino = heapq.heappop(heap)
        nodos += 1


        if estado == OBJETIVO:
            return camino, nodos, time.time() - inicio


        if estado not in visitados:
            visitados.add(estado)
            for mov in MOVIMIENTOS:
                nuevo = mov(estado)
                heapq.heappush(heap, (heuristica(nuevo), nuevo, camino + [mov.__name__]))


    return None, nodos, time.time() - inicio


# ==============================
# A*
# ==============================


def a_star(inicial):
    inicio = time.time()
    heap = [(heuristica(inicial), 0, inicial, [])]
    visitados = set()
    nodos = 0


    while heap:
        f, g, estado, camino = heapq.heappop(heap)
        nodos += 1


        if estado == OBJETIVO:
            return camino, nodos, time.time() - inicio


        if estado not in visitados:
            visitados.add(estado)
            for mov in MOVIMIENTOS:
                nuevo = mov(estado)
                g_nuevo = g + 1
                f_nuevo = g_nuevo + heuristica(nuevo)
                heapq.heappush(heap, (f_nuevo, g_nuevo, nuevo, camino + [mov.__name__]))


    return None, nodos, time.time() - inicio


# ==============================
# MAIN
# ==============================


if __name__ == "__main__":
    inicial = mezclar(OBJETIVO, pasos=2)


    print("Estado inicial:", inicial)
    print("Objetivo:", OBJETIVO)
    print("\n--- RESULTADOS ---\n")


    resultados = []


    for nombre, algoritmo in [
        ("DFS", dfs),
        ("BFS", bfs),
        ("Dijkstra", dijkstra),
        ("Greedy", greedy),
        ("A*", a_star)
    ]:
        camino, nodos, tiempo = algoritmo(inicial)


        resultados.append((nombre, tiempo, nodos, len(camino) if camino else 0))


        print(f"{nombre}:")
        print("  Camino:", camino)
        print("  Longitud:", len(camino) if camino else 0)
        print("  Nodos visitados:", nodos)
        print("  Tiempo:", round(tiempo, 6), "s\n")


    # TABLA FINAL
    print("\n=== TABLA COMPARATIVA ===\n")
    print(f"{'Algoritmo':<10} {'Tiempo(s)':<10} {'Nodos':<10} {'Longitud':<10}")
    for r in resultados:
        print(f"{r[0]:<10} {round(r[1],6):<10} {r[2]:<10} {r[3]:<10}")