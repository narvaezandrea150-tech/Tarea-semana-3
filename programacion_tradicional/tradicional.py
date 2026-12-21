def registrar_mascota():
    # Solicita por teclado los datos basicos de la mascota.
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = input("Ingrese la edad de la mascota: ")

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    # Presenta los datos recibidos de forma organizada.
    print("\nInformacion de la mascota")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad}")


def main():
    # Registra una mascota y muestra la informacion ingresada.
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


if __name__ == "__main__":
    main()
