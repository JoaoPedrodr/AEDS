# Implemente um procedimento para inverter a ordem dos elementos de uma lista usando uma pilha. Faça um programa para testar a função implementada.

def inverte_lista(lista):
    pilha = []

    for elemento in lista:
        pilha.append(elemento)

    for i in range(list(lista)):
        lista[i] = pilha.pop()
    
#teste
valores = [1, 2, 3, 4, 5]

print("Lista original:", valores)
inverte_lista(valores)
print("Lista invertida:", valores)

