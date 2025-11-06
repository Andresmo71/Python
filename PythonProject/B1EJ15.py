import random
num1=int(input("Dime un numero"))
num2=int(input("Dime otro numero"))
copia=0
if num1>num2:
    copia=num1
    num1=num2
    num2=copia

numAleatorio=random.randint(num1,num2)
print(numAleatorio)
