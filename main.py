from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main():
    restaurante = Restaurante("Sabores de la Sierra")

    plato_principal = Producto("P01", "Fritada", 5.50, True)
    bebida = Producto("B01", "Jugo de taxo", 1.75, True)
    restaurante.registrar_producto(plato_principal)
    restaurante.registrar_producto(bebida)

    cliente_1 = Cliente("1801234567", "Segundo Armando Cali Velasco", "0999999999", "correo@ejemplo.com")
    cliente_2 = Cliente("1807654321", "María López", "0988888888", "")
    restaurante.registrar_cliente(cliente_1)
    restaurante.registrar_cliente(cliente_2)

    restaurante.mostrar_menu()
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()
