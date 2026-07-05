from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

def main():
    restaurante = Restaurante("Doña Margarita")

    # Crear objetos Platillo
    pizza = Platillo("Pizza Pepperoni", 8.5, 1200)
    hamburguesa = Platillo("Hamburguesa Clásica", 6.0, 950)

    # Crear objetos Bebida
    cola = Bebida("Coca-Cola", 1.5, 500)
    jugo = Bebida("Jugo de Naranja", 2.0, 300)

    # Agregar productos al restaurante
    restaurante.agregar_producto(pizza)
    restaurante.agregar_producto(hamburguesa)
    restaurante.agregar_producto(cola)
    restaurante.agregar_producto(jugo)

    # Mostrar menú
    restaurante.mostrar_productos()

if __name__ == "__main__":
    main()