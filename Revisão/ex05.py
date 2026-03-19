# Faça uma função exclua todas as chaves pares de uma lista encadeada. O valor de retorno deve ser o número de elementos excluídos. Faça um programa para testar a função implementada.

def excluir_pares(lista):
    quantidade_excluidos = 0

    i = 0
    while i < len(lista):
        if lista[i] % 2 == 0:
            lista.pop(i)
            quantidade_excluidos += 1
        else:
            i += 1

    return quantidade_excluidos

#programa para testar 
valores = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print("Lista original:", valores)

removidos = excluir_pares(valores)

print("Lista após excluir os pares:", valores)
print("Quantidade de elementos excluídos:", removidos)
