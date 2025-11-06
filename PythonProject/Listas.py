import random

lista1=[]
lista2=list()
lista3=[2,4,589,1,44,6,7,2]
lista4=["Eva","Alvaro","Sara"]
lista5=[34,"Jose Maria",False,45.6,2,"Perez",[1,5,"DAM"]]

#Recorrer listas
for elemento in lista5:
    print(elemento)
for i in range(0,len(lista5)):
    print(i+1,"-",lista5[i])
print(lista5[6][2])
matriz =[[1,2,3],[4,5,6],[7,8,9]]
print(matriz[2][0])
#Sumar/concatenar listas
lista6=lista3+lista4
print(lista6)
lista6.extend(lista5)
print(lista6)

#Insertar
lista6.append(8)
print(lista6)
lista6.insert(2 ,333)
print(lista6)

#Eliminar
elementoEliminado=lista6.pop()
print(elementoEliminado)
print(lista6)
elemntoEliminado2=lista6.pop(-2)
print(elemntoEliminado2)
print(lista6)
lista6.remove(2) #Solo la primera aparición
print(lista6)

#Ordenar
lista7=[111,22,333,4,55,6.5,7,1234,3]
lista7.sort()
print(lista7)
lista7.sort(reverse=True)
print(lista7)

#Contar y ver si esta
if 333  in lista7:
    print("Esta en la lista")
    print("Aparece ",lista7.count(333),"veces")
else:
    print("No esta en esta lista")

print(lista7.index(22)) #te coge el primero
texto="Hola mundo"
lista8=list(texto)
print(lista8)

lista9=[1,2,3,4,5,6,7]
texto2=str(lista9) #lo convierte a una cadena

print(lista9)
vector=matriz[1]
print(vector)

print(lista9[3:])
print(lista9[:6])
print(lista9[1::2])
print(lista9[::-1])

print(random.choice(lista4))
print(random.sample(lista4,2))#Devuelve un subconjunto aleatorio de la lista
random.shuffle(lista4)
print(lista4)#Te DESORDENA la lista

alumnos=["Alvaro","Sara","Eva","Fernando","Juan"]

#Comprobacion si se puede convertir
palabra="33"
if palabra.isdigit()==True:
    print("Puedo convetirlo a entero")
else:
    print("No puedo convertirlo a entero")
palabra2="ac"
if palabra2.isalpha()==True:
    print("No tiene numeros")
else:
    print("Si tiene numeros")
