from modelos.producto import Producto
# Clase hija que representa un platillo.

from modelos.producto import Producto

class Platillo(Producto):

    def __init__(self, nombre, precio, disponible, calorias):
        super().__init__(nombre, precio, disponible)
        self.calorias = calorias

    # Sobrescribimos el método de la clase padre
    def mostrar_informacion(self):
        print("----- PLATILLO -----")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: ${self.obtener_precio()}")
        print(f"Disponible: {self.disponible}")
        print(f"Calorías: {self.calorias}")