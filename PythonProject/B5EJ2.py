n1=int(input("Dime un numero"))
n2=int(input("Dime otro numero"))
if n1>n2:
    copia=n2
    n2=n1
    n1=copia
divisoresComunes=[]
for i in range(1,n2):
    if n1%i==0 & n2%i==0:
        divisoresComunes.append(i)

for i in range(0, len(divisoresComunes)):
    print(i+1,"-",divisoresComunes[i])