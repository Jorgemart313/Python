import datetime

mi_hora = datetime.time(17,25,50,1500)
print(mi_hora.second)
print(mi_hora)

mi_dia = datetime.date(2025,7,14)
print(mi_dia.ctime())

datos = datetime.datetime(2025,5,15,22,10)
datos = datos.replace(month= 11)
print(datos)