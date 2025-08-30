# Ejercicio 2: Algoritmos Recursivos
import time

# -------- MCD con recursión --------
def mcd_recursivo(a, b):
    if b == 0:
        return a
    else:
        return mcd_recursivo(b, a % b)

# -------- MCD con iteración --------
def mcd_iterativo(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# -------- Conteo recursivo en lista anidada --------
def contar_recursivo(lista):
    total = 0
    for x in lista:
        if isinstance(x, list):
            total += contar_recursivo(x)  
            total += 1
    return total

# -------- Conteo iterativo en lista anidada --------
def contar_iterativo(lista):
    total = 0
    pila = [lista]
    while pila:          
        actual = pila.pop()
        for x in actual:
            if isinstance(x, list):
                pila.append(x)
            else:
                total += 1
    return total

# -------- Pruebas --------
print("MCD recursivo de 252 y 105:", mcd_recursivo(252, 105))
print("MCD iterativo de 252 y 105:", mcd_iterativo(252, 105))

lista = [1, [2, 3], [4, [5, 6]], 7]
print("\nLista:", lista)
print("Conteo recursivo:", contar_recursivo(lista))
print("Conteo iterativo:", contar_iterativo(lista))

# -------- Análisis --------
print("\nANÁLISIS:")
print("El MCD recursivo usa llamadas a la misma función, mientras que el iterativo usa un bucle.")
print("Ambos dan el mismo resultado, pero el iterativo suele ser un poco más rápido.")
print("Para contar elementos en listas anidadas, la versión recursiva es más fácil de escribir.")
print("La versión iterativa también funciona bien usando una pila auxiliar.")
print("En listas grandes, la recursiva puede ser más lenta por tantas llamadas.")
