# Modelo Cliente: representa una persona que consume en el restaurante


class Cliente:
    """Cliente del restaurante."""

    def __init__(self, nombre, cedula, mesa):
        # Atributos del cliente
        self.nombre = nombre
        self.cedula = cedula
        self.mesa = mesa
        self.pedido = []  # lista de productos que pidió

    def agregar_al_pedido(self, producto):
        """Agrega un producto al pedido del cliente."""
        self.pedido.append(producto)

    def calcular_total(self):
        """Suma el precio de todos los productos del pedido."""
        total = 0
        for producto in self.pedido:
            total += producto.precio
        return total

    def __str__(self):
        return f"Cliente: {self.nombre} | C.I.: {self.cedula} | Mesa: {self.mesa}"