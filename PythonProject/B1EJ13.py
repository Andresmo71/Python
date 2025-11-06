import random

dados=int(input("Dime cuantos dados usaras"))
dadoImpar= False
while dadoImpar!= True:
    caras=int(input("Dime cuantas caras tienen"))
    if caras%2==0:
        dadoImpar=True
    else:
        print("Las caras deben de ser impares")


dado=0
i=0
while i != dados:
    dado=random.randint(1,caras)
    print(dado)
    i+=1