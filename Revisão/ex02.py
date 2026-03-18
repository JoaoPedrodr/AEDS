a= float(input("Digite o valor de a:"))
b= float(input("Digite o valor de b:"))
c= float(input("Digite o valor de c:"))

temp = a
a= b
b= c
c= temp

print(f"O valor de a é {a}, o de b {b} e o de c {c}")