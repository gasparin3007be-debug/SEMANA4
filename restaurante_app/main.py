# Punto de arranque del programa
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear el restaurante
restaurante = Restaurante("Sabor Esmeraldeño")

# Crear productos
encebollado = Producto("Encebollado", "Plato fuerte", 4.50)
jugo = Producto("Jugo de maracuyá", "Bebida", 1.50)
tigrillo = Producto("Tigrillo", "Desayuno", 3.00)

# Agregar productos al servicio
restaurante.agregar_producto(encebollado)
restaurante.agregar_producto(jugo)
restaurante.agregar_producto(tigrillo)

# Crear clientes y sus pedidos
cliente1 = Cliente("Ana Torres", "0801234567", 1)
cliente2 = Cliente("Luis Mera", "0907654321", 2)
cliente1.agregar_al_pedido(encebollado)
cliente1.agregar_al_pedido(jugo)
cliente2.agregar_al_pedido(tigrillo)

# Agregar clientes al servicio
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar la información en consola
restaurante.mostrar_productos()
restaurante.mostrar_clientes()