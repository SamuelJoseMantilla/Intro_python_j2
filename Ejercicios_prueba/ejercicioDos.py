'''
Realizar un proagrama que permita leer la edad de N cantidad de estudiantes y muestre un resumen estadistico indicando lo siguiente:
1. total de estudiantes ingreados.
2. total de estudiantes mayores de edad.
3. total de estudiantes entre 18 y 25 años.
4. total de estudiantes entre 26 y 30 años.
5. total de estudiantes mayores de 30 años.

el programa debe preguntar al usuario si desea continuar agregando otro estudiante.
'''
import os
edadEstudiante = 0
totalEstudiantes = 0
estudiantesEntre18y25 = 0
estudiantesMayores = 0
estudiantesEntre26y30 = 0
estudiantesMayores30 = 0

while(True):
    os.system('clear')
    edadEstudiante = int(input('Ingrese la edad del estudiante :'))
    totalEstudiantes +=1
    opcion = int(input('Ingrese si desea seguir ingresando estudinates\n 1.Si\n 2.no\n :' ))
    if edadEstudiante >=18:
        estudiantesMayores += 1

    if (edadEstudiante >=18) and (edadEstudiante <= 25):
        estudiantesEntre18y25 +=1

    elif (edadEstudiante >= 26) and (edadEstudiante <=30):
        estudiantesEntre26y30 +=1
            
    elif (edadEstudiante > 30):
        estudiantesMayores30 +=1
        
    os.system('clear')
    match opcion:

        case 1:
            continue
            
        case 2:
           
            break

print(f'El total de estudiantes es de {totalEstudiantes}')
print(f'total de estudiantes mayores de edad es: {estudiantesMayores}')
print(f'total de estudiantes entre 18 y 25: {estudiantesEntre18y25} ')
print(f'total de estudiantes entre 26 y 30: {estudiantesEntre26y30}')
print(f'Total de estudiantes mayores de 30 es: {estudiantesMayores30}')