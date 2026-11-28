menu = -1

while menu != 0:
    print("===============================")
    print("Escolha uma das opções abaixo:")
    print("===============================")
    print("")
    print("\t 1 - Soma")
    print("\t 2 - Subtração")
    print("\t 3 - Divisão")
    print("\t 4 - Multiplicação")
    print("\t 0 - Sair")
    print("")
    menu = int(input("Informe a opção desejada: "))

    if menu == 1:
        print("")
        print("Você escolheu a opção de SOMA")
        print("")
        n1 = int(input("Informe o primeiro número: "))
        n2 = int(input("Informe o segundo número: "))
        resultado = n1 + n2
        print("")
        print(f"A soma entre {n1} e {n2} é: {resultado}")
        print("")

    elif menu == 2:
        print("")
        print("Você escolheu a opção de SUBTRAÇÃO")
        print("")
        n1 = int(input("Informe o primeiro número: "))
        n2 = int(input("Informe o segundo número: "))
        resultado = n1 - n2
        print("")
        print(f"A subtração entre {n1} e {n2} é: {resultado}")
        print("")

    elif menu == 3:
        print("")
        print("Você escolheu a opção de DIVISÃO")
        print("")
        n1 = int(input("Informe o primeiro número: "))
        n2 = int(input("Informe o segundo número: "))
        resultado = n1 / n2
        print("")
        print(f"A divisão entre {n1} e {n2} é: {resultado}")
        print("")

    elif menu == 4:
        print("")
        print("Você escolheu a opção de MULTIPLICAÇÃO")
        print("")
        n1 = int(input("Informe o primeiro número: "))
        n2 = int(input("Informe o segundo número: "))
        resultado = n1 * n2
        print("")
        print(f"A multiplicação entre {n1} e {n2} é: {resultado}")
        print("")

    elif menu == 0:
        print("")
        print("Você escolheu a opção de SAIR")
        print("")