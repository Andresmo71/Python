import random
dados=int(input("Dime cuantos dados vas a usar"))
lista=[dados]
mismo=False
contadorTiradas=0
cadenaTiradas=""
while(mismo!=True):
    cadenaTiradas = ""
    for elemento in range(len(lista)):
        lista[elemento]=random.randint(1 ,6)
        cadenaTiradas+=str(lista[elemento])
        contadorTiradas+=1
    print(cadenaTiradas)
    numero=lista[0]
    if (lista.count(numero) == len(lista)):
        mismo=True
print("Se han necesitado",contadorTiradas,"para que todos los dados sean iguales")



