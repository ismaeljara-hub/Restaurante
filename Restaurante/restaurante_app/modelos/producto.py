# Clase padre que representa cualquier producto del restaurante.

class Producto:

    def __init__(self, nombre, precio, disponible):
        self.nombre = nombre
        self.__precio = precio      # Atributo encapsulado
        self.disponible = disponible

    # Devuelve el precio del producto
    def obtener_precio(self):
        return self.__precio

    # Permite modificar el precio solo si es válido
    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("Error: el precio debe ser mayor que cero.")

    # Método que será sobrescrito por las clases hijas
    def mostrar_informacion(self):
        print(f"Producto: {self.nombre}")
        print(f"Precio: ${self.__precio}")
        print(f"Disponible: {self.disponible}")