class Restaurante:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def mostrar_productos(self):
        print(f"\n Menú del restaurante {self.nombre}:")
        for producto in self.productos:
            # Polimorfismo: cada clase hija ejecuta su propia versión de mostrar_informacion()
            print(producto.mostrar_informacion())