import os

CARPETA = 'contactos/'
EXTENSION = '.txt'

def app():
    crear_directorio()
    mostrar_menu()

    preguntar = True
    while preguntar:
        opcion = input('seleccione una opcion: \r\n')
        opcion = int(opcion)

        if opcion == 1:
            agregar_contacto()
            preguntar = False
        elif opcion == 2:
            print('Editar Contacto')
            preguntar = False
        elif opcion == 3:
            print('Ver Contactos')
            preguntar = False 
        elif opcion == 4:
            print('Buscar Contacto')
            preguntar = False 
        elif opcion == 5:
            print('Eliminar Contacto')
            preguntar = False  
        else:
            print('Opcion no valida, intente de nuevo')

def agregar_contacto():
    print('Escribe los datos para agregar el nuevo contacto')
    nombre_contacto = input('Nombre del contacto:\r\n')

    with open(CARPETA + nombre_contacto + EXTENSION, 'w') as archivo:
        archivo.write('Nombre: ' + nombre_contacto + '\r\n') 

def mostrar_menu():
    print('Seleccione del Menu lo que desea hacer:')
    print('1) Agregar Nuevo Contacto')
    print('2) Editar Contacto')
    print('3) Ver Contactos')
    print('4) Buscar Contactos')
    print('5) Eliminar Contactos')

def crear_directorio():
    if not os.path.exists(CARPETA):
        os.makedirs(CARPETA)

app()

