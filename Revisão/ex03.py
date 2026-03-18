#Faça um programa que leia 10 números, armazene em um vetor e imprima o maior valor, o menor valor e a média.

numeros = []

for i in range (10): 
    n = float(input("Digite um número:"))
    numeros.append(n)

maior = max(numeros)
menor = min(numeros)
media = sum(numeros) / len(numeros)

print(f"Maior: {maior}")
print(f"Menor: {menor}")
print(f"Média: {media}")
