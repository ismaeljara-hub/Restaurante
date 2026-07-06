# Clase hija que representa una bebida.

from modelos.producto import Producto

class Bebida(Producto):

    def __init__(self, nombre, precio, disponible, volumen_ml):
        super().__init__(nombre, precio, disponible)
        self.volumen_ml = volumen_ml

    # Sobrescribimos el método mostrar_informacion()
    def mostrar_informacion(self):
        print("----- BEBIDA -----")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: ${self.obtener_precio()}")
        print(f"Disponible: {self.disponible}")
        print(f"Volumen: {self.volumen_ml} ml")