class Nodo:
    def __init__(self,dato):        #en __init__  son dos guiones bajos de cada lado
        self.dato=dato
        self.siguiente=None
#CREACION DE UN NODO INDIVIDUAL
nodo_singular = Nodo("Primer Dato")
print(nodo_singular.dato)
print(nodo_singular.siguiente)