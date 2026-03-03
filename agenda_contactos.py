

def mostrar_menu():
    print("\n Agenda de contactos")
    print("1. Agregar contacto")
    print("2. Eliminar contacto")
    print("3. Buscar contacto")
    print("4. Lista de contactos")
    print("5. Salir del programa")

def agregar_contacto(agenda):
    nombre = input("\nIngrese el nombre del contacto: ")
    telefono = input("Ingrese el numero de telefono del contacto: ")
    email = input("Ingrese el correo electronico del contacto: ")
    agenda[nombre] = {"telefono": telefono, "email": email}
    print(f"Contacto {nombre} agregado exitosamente.") 

def eliminar_contacto(agenda):
    nombre = input("\nIngrese el nombre del contacto a eliminar: ")
    if nombre in agenda:
        del agenda[nombre]
        print(f"Contacto {nombre} eliminado exitosamente.")
    else:
        print(f"Contacto {nombre} no encontrado en la agenda.")

def buscar_contactos(agenda):
    nombre = input("\nIngrese el nombre que desea buscar: ")
    if nombre in agenda:
        print(f"Contacto encontrado: \nNombre: {nombre}")
        print(f"Telefono: {agenda[nombre]['telefono']}")
        print(f"Email: {agenda[nombre]['email']}")
    else:
        print(f"Contacto {nombre} no encontrado en la agenda.")

def lista_contactos(agenda):
    if not agenda:
        print("\nLa agenda esta vacia.")
    else:
        print("\nLista de contactos:")
        for nombre, info in agenda.items():
            print(f"Nombre: {nombre}")
            print(f"Telefono: {info['telefono']}")
            print(f"Email: {info['email']}")
            print("-" * 20)

def agregar_contactos():
    agenda = {}

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            agregar_contacto(agenda)
        elif opcion == "2":
            eliminar_contacto(agenda)
        elif opcion == "3":
            buscar_contactos(agenda)
        elif opcion == "4":
            lista_contactos(agenda)
        elif opcion == "5":
            print("Saliendo del programa...")
            break
        else:
            print("Opcion no valida. Intente de nuevo.")

agregar_contactos()