#Faça uma função que particione uma fila em duas outras filas, uma contendo elementos de chave par e outra de chave ímpar. Faça um programa para testar a função implementadas.

from collections import deque

def particionar_fila(fila):
    fila_pares = deque()
    fila_impares = deque()

    for elemento in fila:
        if elemento % 2 == 0:
            fila_pares.append(elemento)
        else:
            fila_impares.append(elemento)

    return fila_pares, fila_impares

#teste
fila_original = deque([3, 8, 5, 2, 7, 4, 10, 11])

pares, impares = particionar_fila(fila_original)

print("Fila original:", list(fila_original))
print("Fila com elementos pares:", list(pares))
print("Fila com elementos ímpares:", list(impares))
