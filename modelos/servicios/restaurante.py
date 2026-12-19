from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.productos: list[Producto] = []
        self.clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> None:
        self.productos.append(producto)

    def registrar_cliente(self, cliente: Cliente) -> None:
        self.clientes.append(cliente)

    def mostrar_menu(self) -> None:
        print(f"\n--- Menú de {self.nombre} ---")
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self) -> None:
        print(f"\n--- Clientes de {self.nombre} ---")
        for cliente in self.clientes:
            print(cliente)
