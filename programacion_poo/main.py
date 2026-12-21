from mascota import Mascota


def main():
    mascotas = []

    for numero in range(1, 3):
        print(f"\nDatos de la mascota {numero}")
        nombre = input("Ingrese el nombre de la mascota: ")
        especie = input("Ingrese la especie de la mascota: ")
        edad = input("Ingrese la edad de la mascota: ")

        mascota = Mascota(nombre, especie, edad)
        mascotas.append(mascota)

    for mascota in mascotas:
        mascota.mostrar_informacion()


if __name__ == "__main__":
    main()
