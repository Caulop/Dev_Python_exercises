"""  Tutoria 1 PY C5M2
Que es una clase: Es como una plantilla es como un plano para crear un objeto y con el metodo (__init__(Metodo Constructor))

"""

class Avion:
    def __init__(self, motor, marca, tipo, capacidad):
        self.motor = motor
        self.masrca = marca
        self.tipo = tipo
        self.capacidad = capacidad
    
    def __str__(self):
        return f"Avion(motor={self.motor}, marca={self.masrca}, tipo={self.tipo}, capacidad={self.capacidad})"
        
avion1 = Avion("Rolls-Royce Tren 1000", "Boing", "Comercial", 300)
avion2 = Avion("CFM56-3B", "Tucano", "Combate", "2")
avion3 = Avion("TPE331", "Gavilan", "Avioneta", "6")

print(avion1)

"""Un metodo constructor es una funcion pero es una ficncion especial que se le llama (__init__) y eso se ejecuta automaticamente cada vez que 
se crea un nuevo objeto de su clase es decir si tenemos avion1 se va a ejecutar ese metodo construcatr y va a formar ese obejto avion1 la funcion de ese metodo
es inicializar el estado de el objeto, lo que hace es asignar valores a alos atributos eso se hace para cada objeteo se cree en un estado inicial"""