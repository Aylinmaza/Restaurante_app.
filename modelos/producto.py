# modelos/producto.py
class Producto:
    def __init__(self, nombre: str, precio: float, descripcion: str, disponible: bool = True):
        self.nombre = nombre
        self.__precio = precio       # atributo encapsulado
        self.descripcion = descripcion
        self.disponible = disponible
    def obtener_precio(self) -> float:
        return self.__precio

    def cambiar_precio(self, nuevo_precio: float):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print(" El precio debe ser mayor a 0.")

    def mostrar_informacion(self) -> str:
        estado = "Disponible" if self.disponible else "No disponible"
        return f"{self.nombre} - ${self.__precio:.2f} | {self.descripcion} ({estado})"

    def __str__(self) -> str:
        return self.mostrar_informacion()
