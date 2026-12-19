# Tarea Semana 4: Organización modular con POO

**Estudiante:** Bryan Steven Escobar Lara

## Descripción
Sistema básico de gestión de un restaurante desarrollado en Python con
Programación Orientada a Objetos. Permite registrar productos y clientes, asignar
productos al pedido de cada cliente y mostrar la información en consola con el
total a pagar.

## Estructura del proyecto
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py

- **modelos/producto.py:** clase `Producto` (nombre, categoría y precio).
- **modelos/cliente.py:** clase `Cliente` (nombre, cédula, mesa y pedido).
- **servicios/restaurante.py:** clase `Restaurante`, que administra las listas
  de productos y clientes.
- **main.py:** punto de arranque. Crea los objetos, los agrega al servicio y
  muestra la información.

## Ejecución
cd restaurante_app
python main.py

## Reflexión
Modularizar el software permite que cada archivo tenga una sola responsabilidad:
los modelos representan los datos, el servicio gestiona las operaciones y
main.py solo ejecuta el programa. Así el código es más ordenado, fácil de
entender y de corregir, y se pueden agregar nuevas clases sin afectar el resto.
