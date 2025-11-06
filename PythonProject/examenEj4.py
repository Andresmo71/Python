cantidadSegundos=int(input("De cuantos segundos hablamos"))
segundos=int(cantidadSegundos%60)
minutos=int((cantidadSegundos%3600)/60)
min=int(cantidadSegundos/60)
horas=int((min/60)%24)
dias=int((cantidadSegundos/86400))

print(cantidadSegundos,"son ",dias,"dias, ",horas," horas, ",minutos," minutos y ",segundos," segundos")



