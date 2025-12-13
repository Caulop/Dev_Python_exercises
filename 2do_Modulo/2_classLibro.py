#refactorizacion
# CLASE 2: Refuerzo práctico de modelado de clases y encapsulamiento. PY C5U2
from dataclasses import dataclass

@dataclass # Esto es una anotacion sirve para documentar y sirve para cambiar el sentido de donde lo aplico 
class Libro:
    _titulo: str # Titulo, autor y demas son los atributos osea Variables 
    _autor: str                     # Tambien son atributos protegidos
    _isbn: str # El isbn es el codigo universal de un libro                         
    _precio: float
    
    @property
    def titulo(self) -> str:
        return self._titulo
    
    @titulo.setter
    def titulo(self, valor:str) -> None:
        if isinstance(valor, str) and valor.strip():
            self._titulo = valor
        else:
            raise ValueError("El titulo debe ser un texto valido")
        
    @property
    def autor(self ) -> str:
        return self._autor
        
    @autor.setter
    def autor(self, valor: str) -> None:
        if isinstance(valor, str) and valor.strip():
            self._autor = valor
        else:
            raise ValueError ("El autor debe ser un texto valido")
            
    @property
    def isbn(self) -> str: # 9785.123.457 - 1
        return self._isbn
            
    @isbn.setter
    def isbn(self, valor: str) -> None:
        if isinstance(valor, str) and valor.strip():
            self._isbn = valor
        else:
            raise ValueError("EL ISBN  debe ser un texto valido")
                
    @property
    def precio(self) -> float:
        return self._precio
    
    @precio.setter
    def precio (self, valor: float) -> None:
        if isinstance(valor, float) and valor > 0:
            self._precio = valor
        else:
            raise ValueError("El precio debe ser un numero entero o c/decimales")
        
    def __repr__(self) -> str:
        return(
            f"libro(titulo=' {self._titulo}', autor=' {self._autor}', "
            f"ISBN=' {self._isbn}', precio=' {self._precio}')"
            )
        
def main() -> None:
    libro = Libro("Cien años de soledad", "Gabriel Garcia Marquez", "321-456-987", 10000.00)
            
    print("\n*** informacion  del Libro acttualizados***")
    
    print("libro")
    Libro.precio = 185500.00
    Libro.titulo = "100 años de soledad"
            
    print("*** Datos de Libro acttualizados***")
    print("Libro")
            
    print("***<<< Programa Finalizado >>>***")
            
if __name__ == "__main__":
    main()
    
    
    
    
