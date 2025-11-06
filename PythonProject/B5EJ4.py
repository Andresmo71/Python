fraseDeUsuario=str(input("Dime una frase"))
palabra=""
contadorPalabras=[]
for i in range(0, len(fraseDeUsuario)):
    if fraseDeUsuario[i]!=" ":
        palabra+=fraseDeUsuario[i]
    else:
        if palabra!="":
            contadorPalabras.append(palabra)
            palabra=""
if palabra != "":
    contadorPalabras.append(palabra)
for elemento in fraseDeUsuario:
    for
print(len(contadorPalabras))
