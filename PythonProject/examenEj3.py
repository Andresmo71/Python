from contextlib import nullcontext

lista=[20,45,55,29,20,24,14,45,20]
hayRepetidos=False
listaYaMirados=[]
listaRepetidos=[]
cont=0
for elemento in lista:
    vecesRepetido=0

    if elemento not in listaYaMirados :
        vecesRepetido=lista.count(elemento)
        if vecesRepetido > 1:
            listaRepetidos.append(elemento)
        if len(listaRepetidos)!=0:
            print("El numero ",elemento," aparece ",vecesRepetido," veces")
        listaYaMirados.append(elemento)
        hayRepetidos=True
if len(listaRepetidos) == 0:
     print("No hay elementos repetidos")

