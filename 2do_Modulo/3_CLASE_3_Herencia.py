"""CLASE 3: Herencia, Polimorfismo e Interfaces. PY C5M2
* Encapsulamiento
* Herencia
* Polimorfismo
* Abstraccion
"""
class Vehiculo:
    def mover(self):
        print("El vehiculo se esta moviendo")
        
class Carro(Vehiculo):
    pass 

def main():
    vehiculo1 = Vehiculo()
    carro1 = Carro()
    
    print("Vehiculo")
    vehiculo1.mover()
    
    print("Carro que hereda de las superclase Vehiculo")
    carro1.mover()
    
if __name__=="__main__":
    main()