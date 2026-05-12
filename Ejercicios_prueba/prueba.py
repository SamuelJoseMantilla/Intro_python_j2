import os
os.system('clear')
while (True):
    os.system('clear')
    dia = int(input('Ingrese numero del dia de la semana: '))
    if (dia > 7) or (dia <= 0):
        print('Dia invalido')
        x = input('Presione Enter para continuar')
    else:
        break

match dia:
    case 1:
        print('Domingo')
    case 2:
        print('lunes')
    case 3:
        print('Martes')
    case 4:
        print('Miercoles')
    case 5:
        print('Jueves')
    case 6:
        print('Viernes')
    case _:
        print('Sabado')