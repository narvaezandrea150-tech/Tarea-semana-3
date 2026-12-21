class Mascota:
    def __init__(self, nombre, especie, edad):
        # Guarda los datos de una mascota en sus atributos.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        # Muestra los atributos de esta mascota.
        print("\nInformacion de la mascota")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad}")

    def hacer_sonido(self):
        # Representa el sonido de la mascota.
        print(f"{self.nombre} hace un sonido.")
