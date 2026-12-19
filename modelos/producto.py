class Producto:
    def __init__(self, codigo: str, nombre: str, precio: float, disponible: bool = True):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.disponible = disponible

    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "No disponible"
        return f"Producto: {self.nombre} ({self.codigo}) - ${self.precio:.2f} | {estado}"
