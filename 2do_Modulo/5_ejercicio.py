from abc import ABC, abstractmethod


# Interfaz para generar reportes
class GenerarReporte(ABC):
    
    @abstractmethod
    def generar_reporte(self) -> None:
        pass

class SistemaPago(ABC):
        def __init__(self, monto: float) -> None:
            self.monto = monto
            
        @abstractmethod
        def procesar_pago(self.) -> None:
            pass

class PagoCriptomoneda(SistemaPago):
    def procesar_pago(self) -> None:
         print(f"Procesando el pago con criptomoneda po ${self.monto:,.2f}")
         
class PagoBancario(SistemaPago, GenerarReporte):
    
    def procesar_pago(self) -> None:
        print(f"proceso transferencia bancaria por un monto de ${self.monto:,.2f}")
        
    def generar_reporte
        