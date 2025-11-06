import random
quiniela=""
for c in range (0,15):
    num=random.randint(1,3)
    if num==3:
        num="X"
    quiniela+="Partido "+str(c)+": "+str(num)+"\n"
print(quiniela)