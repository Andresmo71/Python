import random

dados=int(input("Dime cuantos dados usaras"))
caras=int(input("Dime cuantas caras tienen"))
dado=0
i=0
while i != dados:
    dado=random.randint(1,caras)
    print(dado)
    i+=1