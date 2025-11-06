import random
dados=int(input("Dime cuantos dados vas a usar"))
lista=[]
mismo=False
contadorTiradas=0
cadenaTiradas=""
while mismo!=True:
    lista=[]
    cadenaTiradas=""
    for i in range(dados):
        numero=random.randint(1,6)
        lista.append(numero)
        cadenaTiradas+=str(numero)+" "
    contadorTiradas+=1
    print(cadenaTiradas)
    if lista.count(lista[0])== dados :
        mismo=True
        print("Se han necesitado",contadorTiradas,"hasta que todos los dados han salido iguales")

