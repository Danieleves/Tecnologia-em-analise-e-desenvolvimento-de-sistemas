#Programa que funciona como calculadora simples, utilizando switch case para realizar as operações matemáticas básicas
resultado = 0
sair = False
while sair == False:
    print ("----------------------------------")
    print ("Calculadora")
    print ("1. Adição")
    print ("2. Subtração")
    print ("3. Multiplicação")
    print ("4. Divisão")
    print ("Pressione M para sair")
    print ("----------------------------------")
    x = (input("Escolha o primeiro número: "))
    if(x == "M"):
        print("Você escolheu sair, obrigado por utilizar a calculadora!")
        break
    y = (input("Escolha o segundo número: "))
    if(y == "M"):
            print("Você escolheu sair, obrigado por utilizar a calculadora!")
            break
    else:
        opcao = int(input("Escolha a operação desejada (1-4): "))
        if(opcao == "M"):
            print("Você escolheu sair, obrigado por utilizar a calculadora!")
            break
        elif(opcao >= 1 and opcao <= 4):
            match (opcao):
                case (1):
                    resultado = int(x) + int(y)
                    print("O resultado da adição é: ", resultado)
                case (2):
                    resultado = int(x) - int(y)
                    print("O resultado da subtração é: ", resultado)
                case (3):
                    resultado = int(x) * int(y)
                    print("O resultado da multiplicação é: ", resultado)
                case (4):
                    if int(y) != 0:
                        resultado = int(x) / int(y) 
                        print("O resultado da divisão é: ", resultado)
        