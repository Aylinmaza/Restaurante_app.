from modelos.producto import Producto

class Platillo(Producto):
    def __init__(self, nombre: str, precio: float, calorias: int, disponible: bool = True):
        super().__init__(nombre, precio, disponible)
        self.calorias = calorias

    def mostrar_informacion(self):
        return f" Platillo: {self.nombre} - ${self.obtener_precio():.2f} - {self.calorias} kcal"
