import random

numeros=[]

for i in range(1,49):
    numeros.append(i)
print("Tu primitiva es: ",random.sample(numeros,6))