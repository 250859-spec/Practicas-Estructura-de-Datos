class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None


class ArbolBinarioBusqueda:
    def __init__(self):
        self.raiz = None

    def insertar(self, valor):
        if self.raiz is None:
            self.raiz = Nodo(valor)
        else:
            self._insertar_recursivo(self.raiz, valor)

    def _insertar_recursivo(self, actual, valor):
        if valor < actual.valor:
            if actual.izquierda is None:
                actual.izquierda = Nodo(valor)
            else:
                self._insertar_recursivo(actual.izquierda, valor)
        elif valor > actual.valor:
            if actual.derecha is None:
                actual.derecha = Nodo(valor)
            else:
                self._insertar_recursivo(actual.derecha, valor)

    def buscar(self, valor):
        return self._buscar_recursivo(self.raiz, valor)

    def _buscar_recursivo(self, actual, valor):
        if actual is None:
            return False
        if actual.valor == valor:
            return True
        if valor < actual.valor:
            return self._buscar_recursivo(actual.izquierda, valor)
        return self._buscar_recursivo(actual.derecha, valor)

    def inorden(self):
        elementos = []
        self._inorden_recursivo(self.raiz, elementos)
        return elementos

    def _inorden_recursivo(self, actual, elementos):
        if actual is not None:
            self._inorden_recursivo(actual.izquierda, elementos)
            elementos.append(actual.valor)
            self._inorden_recursivo(actual.derecha, elementos)


arbol = ArbolBinarioBusqueda()
for numero in [50, 30, 70, 20, 40, 60, 80]:
    arbol.insertar(numero)

print("Recorrido inorden (ordenado):", arbol.inorden())
print("¿Existe el 40?:", arbol.buscar(40))
print("¿Existe el 99?:", arbol.buscar(99))
