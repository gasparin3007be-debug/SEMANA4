# Servicio Restaurante: administra los productos y clientes del sistema


class Restaurante:
    """Gestiona las operaciones principales del restaurante."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []  # productos registrados
        self.clientes = []   # clientes registrados

    def agregar_producto(self, producto):
        """Registra un producto en el restaurante."""
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        """Registra un cliente en el restaurante."""
        self.clientes.append(cliente)

    def mostrar_productos(self):
        """Muestra el menú de productos."""
        print(f"\n--- Productos de {self.nombre} ---")
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        """Muestra los clientes con su pedido y total a pagar."""
        print(f"\n--- Clientes de {self.nombre} ---")
        for cliente in self.clientes:
            print(cliente)
            for producto in cliente.pedido:
                print(f"   * {producto}")
            print(f"   Total a pagar: ${cliente.calcular_total():.2f}")