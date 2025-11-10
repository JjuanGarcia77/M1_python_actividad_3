import colorama
from colorama import Fore as fr

colors = {
    "green": fr.GREEN,
    "red": fr.RED,
    "yellow": fr.YELLOW,
    "blue" : fr.CYAN,
    "magenta" : fr.MAGENTA
}

print(f"{colors['green']}{'*' * 35}")
print(f"{colors['green']}Bienvenido a colección de animales")
print(f"{colors['green']}*" * 35)

animals = []

while True:
    print(f"{colors['yellow']}\n¿Qué quieres hacer?" f"{colors['blue']}\n 1. Ingresar un animal \n 2. Salir")

    try:
        answer = int(input(f"{colors['yellow']}¿Cuál es tu opción?: "))
        if (answer not in [1, 2]):
            print(f"{colors['red']}Solo se permiten los números 1 o 2. Inténtalo otra vez.")
            continue
    except ValueError:
        print(f"{colors['red']}Por favor, ingresa un números no letras.")
        continue

    if (answer == 2):
        print(f"{colors['blue']}Saliendo del sistema...")
        break

    while True:
        animal = input(f"{colors['yellow']}\nEscribe el nombre del animal"  f"{colors['magenta']}\n(o 'salir' para volver al menú \n "f"{colors['yellow']}\nTu respuesta es: ")
        try:
            if (animal.lower() == 'salir'):
                break
            elif(animal == ''):
                print(f"{colors['red']}El nombre no puede estar vacío.")
            else:
                animals.append(animal)
                print(f"{colors['green']}El animal '{animal}' se agrego correctamente.\n")

                while True:

                    try:
                        message = int(input(f'{colors["yellow"]}Ahora que quieres hacer?' f'{colors["blue"]}\n 1. ver los animales listados \n 2. Borrar un animal por posicion \n 3. Borrar un animal por nombre \n 4. Borrar todos los animales \n 5. Agregar otro animal o salir ' f'{colors["yellow"]}\n Tu respuesta es: '))

                        if(message == 1):
                            print(f"{colors['yellow']}\nTu colección final de animales es:")
                            if(not animals):
                                print(f"{colors['red']} No hay animales agregados...\n Agregemoslo...")
                                break
                            for id in enumerate(animals):
                                print(f"{colors['blue']}{id}\n")
                                continue
                        elif(message == 2):
                            print(f'{colors["yellow"]}\n Estos son los animales guardados: \n')
                            for id in enumerate(animals):
                                print(f"{colors['blue']}{id}\n")
                            if(not animals):
                                print(f"{colors['red']} No hay animales para borrar.\n")
                                continue
                            while True:
                                try:
                                    delete_posision = int(input(f'{colors["yellow"]}Dime la posición del animal que vas a borrar: '))
                                    if(delete_posision < 0 or delete_posision > len(animals)):
                                        print(f'{colors["red"]}La posición no existe. Inténtalo otra vez.\n')
                                        continue
                                    else:
                                        delete = animals.pop(delete_posision)
                                        print(f'{colors["green"]}El animal "{delete}" se ha eliminado exitosamente....\n')
                                        break
                                except ValueError:
                                    print(f'{colors["red"]}Por favor, ingresa un número válido.\n')
                                except IndexError:
                                    print(f'{colors["red"]}La posición no existe. Inténtalo otra vez.\n')
                        elif(message == 3):
                            print(f'{colors["yellow"]} Estos son los animales:\n')
                            for id in enumerate(animals):
                                print(f"{colors['blue']}{id}\n")
                            name = input(f'{colors["yellow"]}Que animal quieres borrar con su nombre? ')
                            animals.remove(name)
                            print(f'{colors["green"]}Su animal se a eliminado exitosa mente....\n')
                            continue
                        elif(message == 4):
                            sure = int(input(f'{colors["yellow"]} Estas seguro de borar todos los animales? {colors["blue"]} \n 1. Si \n 2. No {colors["yellow"]}\n Tu respuesta es: '))

                            if(sure == 1):
                                del animals[:]
                                print(f'{colors["green"]} Se han borrado todos los animales exitosamente..\n')
                                continue
                            elif(sure == 2):
                                print(f'{colors["blue"]} Regresando al menu...\n')
                                continue
                            elif(sure != 1 or 2):
                                print(f'{colors["red"]} Solo se permiten numeros 1 y 2\n Intentemoslo otra vez...\n')
                                continue

                        elif(message == 5):
                            print(f'{colors["blue"]} Regresando...')
                            break
                        elif(message < 1 or message > 5):
                            print(f'{colors["red"]}Solo se permiten los numeros del 1 al 5 \nIngresemoslo otra vez....\n')
                            continue
                        else:
                            print(f'{colors["red"]}No hay animales ingresados\n Ingresemoslo....')
                    except ValueError:
                            print(f'{colors["red"]} Error\n {colors["yellow"]}\nTe informamos: \n {colors["red"]}Verifica bien tu informacion...\n Intentemolos otra vez...\n')
        except ValueError:
            print(f'{colors["red"]} No se permite letras... \n Repitamoslo..')