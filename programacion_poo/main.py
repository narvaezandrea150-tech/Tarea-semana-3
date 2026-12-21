from mascota import Mascota


def main():
    mascotas = []

    # Solicita los datos y crea dos objetos Mascota.
    for numero in range(1, 3):
        print(f"\nDatos de la mascota {numero}")
        nombre = input("Ingrese el nombre de la mascota: ")
        especie = input("Ingrese la especie de la mascota: ")
        edad = input("Ingrese la edad de la mascota: ")

        mascota = Mascota(nombre, especie, edad)
        mascotas.append(mascota)

    # Ejecuta los metodos de cada objeto para mostrar sus datos y sonido.
    for mascota in mascotas:
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


if __name__ == "__main__":
    main()
