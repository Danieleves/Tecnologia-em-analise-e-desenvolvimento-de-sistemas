# Programa que calcula o preço total de uma compra de frutas utilizando condicional composta
maca = 2.3
laranja = 3.6
banana = 1.85
preco = 0
condicao = True
while condicao:
    print("Assai Atacados")
    print("--------------")
    print("Maçã: R$ {:.2f}".format(maca))
    print("Laranja: R$ {:.2f}".format(laranja))
    print("Banana: R$ {:.2f}".format(banana))
    print("--------------")
    x = input("Digite o nome da fruta que se deseja comprar (ou 'sair' para encerrar): ")
    if(x == "maçã"):
        preco = float(input("Digite a quantidade que deseja comprar: "))
        print("O preço total da compra é: R$ {:.2f}".format(preco * maca))
        condicao = False
    elif(x == "laranja"):
        preco = float(input("Digite a quantidade que deseja comprar: "))
        print("O preço total da compra é: R$ {:.2f}".format(preco * laranja))
        condicao = False
    elif(x == "banana"):
        preco = float(input("Digite a quantidade que deseja comprar: "))
        print("O preço total da compra é: R$ {:.2f}".format(preco * banana))
        condicao = False
    elif(x == "sair"):
        condicao = False
    print("Obrigado por comprar conosco! Page suas comprar no caixa mais próximo!")

