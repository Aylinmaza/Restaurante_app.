# Sistema de Restaurante en Python

## Estudiante
**Nombre completo:** Aylin Maribel Maza Guamán 

## Descripción del sistema
Este proyecto implementa un sistema modular en Python para administrar un restaurante utilizando Programación Orientada a Objetos (POO).  
El sistema permite definir productos, diferenciarlos en platillos y bebidas, almacenarlos en un menú y mostrar su información de manera organizada en consola.

## Estructura del proyecto
proyecto_restaurante/
│
├── modelos/
│   ├── producto.py      # Clase padre Producto
│   ├── platillo.py      # Clase hija Platillo
│   ├── bebida.py        # Clase hija Bebida
│   └── init.py
│
├── servicios/
│   ├── restaurante.py   # Clase Restaurante (servicio principal)
│   └── init.py
│
└── main.py              # Punto de arranque del programa

## Relación de herencia aplicada
- `Producto` es la clase padre, con atributos comunes como `nombre`, `precio` y `disponibilidad`.  
- `Platillo` y `Bebida` son clases hijas que heredan de `Producto` y agregan atributos propios (`calorias` y `volumen_ml`).  
- Se utiliza `super()` en las clases hijas para reutilizar el constructor de la clase padre.

## Atributo encapsulado
- En la clase `Producto`, el atributo `__precio` está encapsulado.  
- Se accede mediante el método `obtener_precio()` y se modifica con `cambiar_precio()`, validando que el precio sea mayor a cero.

## Método utilizado para demostrar polimorfismo
- El método `mostrar_informacion()` se sobrescribe en `Platillo` y `Bebida`.  
- Al recorrer la lista de productos en `Restaurante.mostrar_productos()`, cada objeto ejecuta su propia versión del método, demostrando polimorfismo.

## Reflexión
Aplicar principios de POO en proyectos Python modulares permite organizar el código de forma clara y escalable.  
La herencia evita duplicación de lógica, la encapsulación protege los datos sensibles y el polimorfismo facilita trabajar con diferentes tipos de objetos de manera uniforme.  
Este enfoque mejora la mantenibilidad, fomenta buenas prácticas y prepara el sistema para crecer con nuevas funcionalidades sin perder orden ni claridad.
