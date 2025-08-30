import random
import time

# --------- Algoritmos de ordenamiento ---------

def seleccion(lista):
    for i in range(len(lista) - 1):
        min_idx = i
        for j in range(i + 1, len(lista)):
            if lista[j] < lista[min_idx]:
                min_idx = j
        lista[i], lista[min_idx] = lista[min_idx], lista[i]
    return lista

def burbuja(lista):
    for i in range(len(lista)):
        for j in range(0, len(lista) - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista

def mergesort(lista):
    if len(lista) <= 1:
        return lista
    mitad = len(lista) // 2
    izquierda = mergesort(lista[:mitad])
    derecha = mergesort(lista[mitad:])
    return mezclar(izquierda, derecha)

def mezclar(izq, der):
    resultado = []
    i = j = 0
    while i < len(izq) and j < len(der):
        if izq[i] < der[j]:
            resultado.append(izq[i])
            i += 1
        else:
            resultado.append(der[j])
            j += 1
    resultado.extend(izq[i:])
    resultado.extend(der[j:])
    return resultado

# --------- Programa principal ---------

N = 20000
lista = [random.randint(0, 1000000) for _ in range(N)]

# Copias de la lista para cada algoritmo
lista1 = lista[:]
lista2 = lista[:]
lista3 = lista[:]

print("Ordenando", N, "números...\n")

inicio = time.time()
mergesort(lista1)
fin = time.time()
t_merge = fin - inicio

inicio = time.time()
seleccion(lista2)
fin = time.time()
t_sel = fin - inicio

inicio = time.time()
burbuja(lista3)
fin = time.time()
t_bub = fin - inicio

# Cuadro comparativo
print("CUADRO COMPARATIVO")
print("---------------------------")
print("Algoritmo   | Tiempo (s)")
print("---------------------------")
print("MergeSort   |", round(t_merge, 4))
print("Selección   |", round(t_sel, 4))
print("Burbuja     |", round(t_bub, 4))
print("---------------------------")

# Análisis
print("\nANÁLISIS:")
print("Se puede ver que MergeSort es el más rápido porque su complejidad es O(n log n).")
print("En cambio, Selección y Burbuja son O(n^2) y se demoran mucho más con 20 000 datos.")
print("Esto confirma que los algoritmos más avanzados son mejores para listas grandes.")
print("Burbuja y Selección sirven más para aprender, pero no para usar en casos reales.")
print("Por eso, cuando se trabaja con muchos datos se recomienda usar MergeSort o similares.")
