from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """Administra productos y clientes registrados en el restaurante."""

    def __init__(self, nombre: str):
        self.nombre = nombre
        self.productos: list[Producto] = []
        self.clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> None:
        """Agrega un producto al catálogo del restaurante."""
        self.productos.append(producto)

    def registrar_cliente(self, cliente: Cliente) -> None:
        """Registra un cliente en el sistema."""
        self.clientes.append(cliente)

    def mostrar_menu(self) -> None:
        """Muestra todos los productos registrados en consola."""
        print(f"\n--- Menú de {self.nombre} ---")
        if not self.productos:
            print("No hay productos registrados.")
            return
        for producto in self.productos:
            print(f"- {producto}")

    def mostrar_clientes(self) -> None:
        """Muestra todos los clientes registrados en consola."""
        print(f"\n--- Clientes de {self.nombre} ---")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cliente in self.clientes:
            print(f"- {cliente}")