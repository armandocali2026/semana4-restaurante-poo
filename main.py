# Punto de entrada del sistema "Sabores de la Sierra"
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main() -> None:
    # Instancia principal del servicio de gestión
    restaurante = Restaurante("Sabores de la Sierra")

    # Crear y registrar productos en el menú
    plato_principal = Producto("P01", "Fritada", "Plato fuerte", 5.50, True)
    bebida = Producto("B01", "Jugo de taxo", "Bebida", 1.75, True)
    restaurante.registrar_producto(plato_principal)
    restaurante.registrar_producto(bebida)

    # Crear y registrar clientes
    cliente_1 = Cliente("1801234567", "Segundo Armando Cali Velasco", "0999999999", "correo@ejemplo.com")
    cliente_2 = Cliente("1807654321", "María López", "0988888888", "")
    restaurante.registrar_cliente(cliente_1)
    restaurante.registrar_cliente(cliente_2)

    # Mostrar información registrada en consola
    restaurante.mostrar_menu()
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()