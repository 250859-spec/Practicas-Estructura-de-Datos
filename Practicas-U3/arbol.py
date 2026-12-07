#Ejemplo pequeño en Python (Árbol Binario de Búsqueda)
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None

def imprimir_en_orden(nodo):
    if nodo:
        imprimir_en_orden(nodo.izq)
        print(nodo.valor, end=" ")
        imprimir_en_orden(nodo.der)

# Creación del árbol
raiz = Nodo(10)
raiz.izq = Nodo(5)
raiz.der = Nodo(15)

# Resultado: 5 10 15
imprimir_en_orden(raiz)
