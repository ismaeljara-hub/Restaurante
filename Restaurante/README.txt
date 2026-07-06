# Sistema Restaurante App

## Estudiante

ISMAEL VICENTE JARA MUESES

## Descripción

Este proyecto corresponde a la Semana 6 de Programación Orientada a Objetos. El sistema administra productos de un restaurante utilizando los principios de herencia, encapsulación y polimorfismo.

## Estructura

- modelos/
  - producto.py
  - platillo.py
  - bebida.py

- servicios/
  - restaurante.py

- main.py

## Herencia

La clase Producto es la clase padre. Las clases Platillo y Bebida heredan sus atributos y métodos utilizando `super()`.

## Encapsulación

El atributo `__precio` está encapsulado. Solo puede consultarse mediante `obtener_precio()` y modificarse mediante `cambiar_precio()`, donde se valida que el nuevo precio sea mayor que cero.

## Polimorfismo

Las clases Platillo y Bebida sobrescriben el método `mostrar_informacion()`. Al recorrer la lista de productos en la clase Restaurante, cada objeto muestra información distinta según su tipo.

## Reflexión

La Programación Orientada a Objetos permite organizar mejor el código, reutilizar funcionalidades mediante la herencia y proteger los datos con encapsulación. Además, el polimorfismo facilita trabajar con distintos tipos de objetos utilizando una misma interfaz, haciendo que los programas sean más claros, escalables y fáciles de mantener.