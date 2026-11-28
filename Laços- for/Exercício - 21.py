#Faça um programa que receba 15 números inteiros e imprima na tela a somatória dos 15 números.

soma = 0
for i in range(1,16,1):
    n = int(input(f"Informe o {i}º número: "))
    soma += n
print(f"A somatória dos 15 números é: {soma}")