from abc import ABC, abstractmethod

class Empeleado(ABC):
    def __init__(self, nombre: str) -> None:  # CONSTRUCTOR
        self._nombre = None # VARIABLE PRIBADA
        self.nombre = nombre # SERER
        
    @property # DECORADOR 
    def nombre(self) -> str:    # GERER 
        return self._nombre     # Y SERER
    
    @nombre.setter # EL SETTER ES PARA MUTAR 
    def nombre(self, valor: str) -> None:
        if isinstance(valor,str) and valor.strip():
            self._nombre = valor.strip()
        else:
            raise ValueError("El nombre debe ser un texto no vacio")
        
    @abstractmethod
    def trabajar(self.) -> None:
        pass
            
class Gerente (Empeleado):
    def trabajar(self) -> None:
        print(f"{self.nombre} esta gestionando estrategias empresariales.")
        