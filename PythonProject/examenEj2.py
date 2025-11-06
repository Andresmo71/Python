import random
cadena=str(input("Dime una frase"))
resultado=""
cadenaDesordenada=[]
for i in cadena:
    cadenaDesordenada.append(i)
random.shuffle(cadenaDesordenada)
for e in cadenaDesordenada:
    resultado+=str(e)
print("Resultado: ",resultado)