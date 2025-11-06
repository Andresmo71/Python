import random
tiradas=0
boolean=0
while boolean!=1:
    tiradas+=1
    dado1=random.randint(1,6)
    dado2 = random.randint(1, 6)
    print("Dado 1: ",dado1)
    print("Dado 2: ",dado2)
    if dado1== dado2:
        boolean=1
print("Se han hecho ",tiradas," tiradas hasta que los dos dados han salido igual")

