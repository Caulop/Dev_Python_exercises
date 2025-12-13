
"""CLASE 1: Clases, Objetos, Constructores. PY C5M2"""

"""class  Libro:
    # metodo constructor
    def __init__(self,  titulo, autor, isbn, precio):
        self.titulo = titulo
        self.autor = autor        # estos son los atributos genericos
        self.isbn = isbn                de la clase
        self.precio = precio

# en python el self es el objeto
    
libro1 = Libro("El camino de el artista", "Cesar Lopez", "21654", 70.000) # esta es la instancia de la clase 
    # pyright: ignore[reportUndefinedVariable
print(libro1.titulo)
print(libro1.autor)
"""
#Error en Encapsulamiento
"""
class Libro:
    def __init__(self, titulo, precio):
        self.titulo = titulo
        self.precio = precio

libro2 = Libro("Ciencias", 100)
libro2.precio = 250 # => ERROR nosotor no podemos directamente modificar las variables
print(libro2.precio)
"""
# Encapsulamiento Correcto
"""                         # Modificadores de Acceso
class Libro:
        def __init__(self, titulo, precio):
            self.__titulo = titulo
            self.__precio = precio

        @property
        def get_precio(self):
            return self.__precio
        
        
        def precio (self, nuevo_precio):
            #Validar precio
            if isinstance(nuevo_precio, (int, float)) and nuevo_precio > 0:
                self.__precio = nuevo_precio

            else:
                print("Error a el ingresar el precio de el libro")
            
        def mostrar_info (self):
            print(f"Titulo:{self.__tirulo}")
            print(f"Precio: {self._precio}")"""

"""def main():
    print("\n*** SISTEMA DE REGISTRO DE LIBROS ***")
        
    book1 = Libro ("Biologoa", 1000)
        
    print("Informacion del libro")
        
        # Mostar informacion actual de objeto, instancia, ejemplar
    book1.mostrar_info()
        
        # Mostrar precio actual
    print("Precio actual:", book1.get_precio())
        
        # Cambiar el precio actual del (ERROR)
    book1.set_precio(-100)
        
        # Cambiar nuevamente el precio actual del libro
        
    bool.set_precio(2000)
        
    print("Nuevo precio: ", book1.get_precio())
        
    print("\n Sotware IA finalizado")

    if __name__ == "__main__":
        main()
        """
class Libro:
    
    def __init__(self, titulo, precio):
        self.__titulo = titulo
        self.__precio = precio
        
    @property
    def precio(self):
        return self.__precio
    
    @precio.setter
    def precio(self, nuevo_precio):
        if isinstance(nuevo_precio, (int, float)) and nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("ERROR al ingresar el precio del libro")
    
    def mostrar_info(self):
        print(f"Título: {self.__titulo}")
        print(f"Precio: {self.__precio}")
    
def main():
    print("\n*** SISTEMA DE REGISTRO DE LIBROS ***") 
    
    book1 = Libro("Biología", 1000)
    
    print("Información del libro")
    
    # Mostrar información actual del objeto/instancia/ejemplar
    book1.mostrar_info()
    
    # mostrar el precio actual
    print("Precio actual:", book1.precio)
    
    # Cambiar el precio actual del libro (ERROR)
    book1.precio = 2000
    
    print("Nuevo precio: ", book1.precio)
    
    print("\n Software IA finalizado")

if __name__ == "__main__":
    main()