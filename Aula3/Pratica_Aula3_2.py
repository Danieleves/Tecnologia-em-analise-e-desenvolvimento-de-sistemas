# Programa que calcula o preço total de uma compra de frutas utilizando condicional composta
maca = 2.3
laranja = 3.6
banana = 1.85
precoTotal = 0
continuar = True
condicao = True
while condicao:
    print("Assai Atacados")
    print("--------------")
    print("Maçã: R$ {:.2f}".format(maca))
    print("Laranja: R$ {:.2f}".format(laranja))
    print("Banana: R$ {:.2f}".format(banana))
    print("--------------")
    produto = input("Digite o nome da fruta que se deseja comprar (ou 'sair' para encerrar): ")
    if(produto == "maçã"):
        preco = float(input("Digite a quantidade que deseja comprar: "))
        precoTotal += preco * maca
        print("O preço total da compra é: R$ {:.2f}".format(precoTotal))
        if(continuar):
            continuar = input("Deseja continuar comprando? (s/n): ")
            if(continuar == "n"):
                condicao = False
    elif(produto == "laranja"):
        preco = float(input("Digite a quantidade que deseja comprar: "))
        precoTotal += preco * laranja
        print("O preço total da compra é: R$ {:.2f}".format(precoTotal))
        if(continuar):
            continuar = input("Deseja continuar comprando? (s/n): ")
            if(continuar == "n"):
                condicao = False
    elif(produto == "banana"):
        preco = float(input("Digite a quantidade que deseja comprar: "))
        precoTotal += preco * banana
        print("O preço total da compra é: R$ {:.2f}".format(precoTotal))
        if(continuar):
            continuar = input("Deseja continuar comprando? (s/n): ")
            if(continuar == "n"):
                condicao = False
    elif(produto != "maçã" and produto != "laranja" and produto != "banana" and produto != "sair"):
        print("Produto inválido! Digite um produto válido.")
    elif(produto == "sair"):
        condicao = False

if(condicao == False):
    print("Obrigado por comprar conosco! O preço total da compra é: R$ {:.2f}".format(precoTotal))
    print("Pague no caixa mais próximo. Volte sempre!")
           


