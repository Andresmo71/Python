num1=int(input("Dime un numero"))
num2=int(input("Dime un numero"))
aux=0
listaNumeros=[]
listaCapicua=[]
resultado="Numeros capicua entre ",str(num1),"y",str(num2),": "
if num1>num2:
    aux=num1
    num1=num2
    num2=aux
if num1==num2:
    print("Son iguales")
for i in range(num1,num2+1):
    listaNumeros.append(i)
for elemento in listaNumeros:

    texto=str(elemento)
    cadena=texto[::-1]
    if cadena==texto:
        listaCapicua.append(elemento)
        resultado+=str(elemento),","
if len(listaCapicua)==0:
    print("No hay numeros capicua")
else:
    print(resultado[:len(resultado)-1])
    print("Hay un total de ", len(listaCapicua),"numeros capicua")
