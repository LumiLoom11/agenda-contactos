import os

CARPETA = 'contactos/'

def app():
    crear_directorio()
    mostrar_menu()

preguntar = True
while preguntar:
    opcion = input('seleccione una opcion: \r\n')
    opcion = int(opcion)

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

