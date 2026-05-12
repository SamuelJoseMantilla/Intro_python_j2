'''
Descripcion: Soluciona Calculadora 
'''

import os
os.system('clear')
menu = 0 # variable que guarda la opcion del menu
numeroDos = 0 # vairable que guarda el seguno numero
numeroUNo = 0 # variabla que guarda el primer numero
resultado = 0 # variable que guarda el el resulatado de la operacion
while(True):
    os.system('clear')
    print(' ****BIENVENIDO A LA CALCULADORA**** \n''Opcion 1: Suma \n' 'Opcion 2: Resta\n' 'Opcion 3: Multiplicacion \n' 'Opcion 4: Division \n' 'Opcion 0: Salir \n')
    menu = int(input('Ingrese el numero para moverse en el menu: ')) 
    os.system('clear')

    match menu:
        
        case 1:
             numeroUNo = int(input('Ingrese el primer numero: '))
             numeroDos = int(input('Ingrese el segundo numero: '))

             resultado = numeroUNo + numeroDos
             print(f'Su resultado es {resultado}')

        case 2:
            numeroUNo = int(input('Ingrese el primer numero: '))
            numeroDos = int(input('Ingrese el segundo numero: '))

            resultado = numeroUNo - numeroDos
            print(f'Su resultado es {resultado}')

        case 3:
            numeroUNo = int(input('Ingrese el primer numero: '))
            numeroDos = int(input('Ingrese el segundo numero: '))

            resultado = numeroUNo * numeroDos
            print(f'Su resultado es {resultado}')

        case 4:
            numeroUNo = int(input('Ingrese el primer numero: '))
            numeroDos = int(input('Ingrese el segundo numero: '))

            resultado = numeroUNo / numeroDos
            print(f'Su resultado es {resultado}')

        case 0:
            print('GRACIAS POR VENIR')
            break

        case _:
            print('La opcion ingresada no es valida')
        
    x = input('Presione Enter para continuar')
