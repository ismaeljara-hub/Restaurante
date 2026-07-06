from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

# Crear el restaurante
restaurante = Restaurante()

# Crear platillos
platillo1 = Platillo("Pizza", 12.50, True, 850)
platillo2 = Platillo("Hamburguesa", 9.75, True, 700)

# Crear bebidas
bebida1 = Bebida("Coca Cola", 2.00, True, 500)
bebida2 = Bebida("Jugo de Naranja", 3.50, False, 400)

# Agregar productos al restaurante
restaurante.agregar_producto(platillo1)
restaurante.agregar_producto(platillo2)
restaurante.agregar_producto(bebida1)
restaurante.agregar_producto(bebida2)

# Mostrar todos los productos
restaurante.mostrar_productos()

print("\nProbando encapsulación")

print("Precio actual:", platillo1.obtener_precio())

platillo1.cambiar_precio(15)

print("Nuevo precio:", platillo1.obtener_precio())

print("\nIntentando colocar un precio inválido...")

platillo1.cambiar_precio(-5)