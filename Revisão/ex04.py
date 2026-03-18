#Faça um programa que leia duas matrizes de tamanho 10x10 de dois arquivos.txt e calcule a soma das duas matrizes. Imprima a matriz resultante.

def ler_matriz(nome_arquivo):
    matriz = []

    with open(nome_arquivo, "r") as arquivo:
        for linha in arquivo:
            valores = linha.split()
            linha_numeros = []

            for valor in valores:
                linha_numeros.append(int(valor))

            matriz.append(linha_numeros)

    return matriz

matriz1 = ler_matriz("matiz1.txt")
matriz2 = ler_matriz("matriz2.txt")

resultado = []

for i in range(10):
    linha_resultado = []

    for j in range(10):
        soma = matriz1[i][j] + matriz2[i][j]
        linha_resultado.append(soma)

    resultado.append(linha_resultado)

print("Matriz resultante:")
for linha in resultado:
    print(linha)


