#Pratica mais elaborada que identifica o tipo de um triângulo pelo tamanho dos seus lados
A = int(input("Digite o tamanho do lado A do triângulo: "))
B = int(input("Digite o tamanho do lado B do triângulo: "))   
C = int(input("Digite o tamanho do lado C do triângulo: "))   
if (A + B > C and A + C > B and B + C > A) and (A > 0 and B > 0 and C > 0):
    print("O triângulo é válido")
    if (A == B and B == C):
        print("O triângulo é equilátero")
    if (A == B and B != C):
        print("O triângulo é isósceles")
    if (A != B and B != C and A != C):
        print("O triângulo é escaleno")
else:
    print("O triângulo não é válido")
