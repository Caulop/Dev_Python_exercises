"""Las clase son como los molde de cortar las galletas para que todos los 
elementos (galletas) sean iguales.
"""

# El constructor es el hechizo magico que le da la vida a la clase
class Monstruo():
    def __init__(self, nombre, color, poder):
        self.nombre = nombre
        self.nombre = color
        self.poder = poder

# El proceso de crear objetos o instancias se llama instanciar a partir de una clase 
maryam = Monstruo("Maryam", "rosa", "preguntarlo todo")
rigel = Monstruo("Rigel", "verdecito", "dormirse en tutoria")
juanes = Monstruo("Juanes", "purpurita", "programar")
alexito = Monstruo("Alexito", "amarillo", "hacer empanadas")

# metodos de las acciones que pueden hacer los objetos (superpoderes)

def asustar (self):
    return f"{self.nombre} esta asutando con su poder de {self.poder}"
print