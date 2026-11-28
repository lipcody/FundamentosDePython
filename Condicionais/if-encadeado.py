#programa Viagem ao parque
print("")
print("")
print("======================================================")
print("               VIAGEM AO PARQUE")            
print("======================================================")
print("")

#Dirigir o próprio veículo
#Ir de Uber
#Carona

print("Menu: ")
print("")
print("\t1) Carro próprio") # Exibe a opção 1 do menu
print("\t2) Uber") # Exibe a opção 2 do menu
print("\t3) Carona") # Exibe a opção 3 do menu
print("")

opcao = int(input("Informe a opção desejada: "))

#informe a opção escolhida pelo usuário
if opcao == 1:
    print("")
    print("Você escolheu ir de carro próprio")
    print("")

elif opcao == 2:
    print("")
    print("Você escolheu ir de Uber")
    print("")
    
elif opcao == 3:
    print("")
    print("Você escolheu ir de carona")
    print("")
else:
    print("")
    print("Opção inválida")
    print("")
