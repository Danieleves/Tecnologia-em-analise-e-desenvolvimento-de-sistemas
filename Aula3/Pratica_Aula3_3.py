# Programa que utiliza condicional simples, booleanos e operadores relacionais para verificar algumas expressões matemáticas
bool2 = 7//3 == 1+1
bool3 = 3**2 + 4**2 == 25
bool4 = 2+4+6 > 12
bool5 = 1387%19 == 0
bool6 = 31%2 == 0
bool7 = min(34, 29, 31) < 30
print("O resultado da expressão (2+2) < 4 é:", bool1)
print("O resultado da expressão 7//3 == 1+1 é:", bool2)
print("O resultado da expressão 3**2 + 4**2 == 25 é:", bool3)
print("O resultado da expressão 2+4+6 > 12 é:", bool4)
print("O número 1387 é divisível por 19:", bool5)
print("O número 31 é divisível por 2:", bool6)
print("O menor número entre (34, 29, 31) é menor que 30:", bool7)
bool8 = int(input("Digite o ano: "))
if(bool8 % 4 == 0):
    print("O ano digitado é bissexto")
else :
    print("O ano digitado não é bissexto")
