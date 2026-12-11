
from nodos import NodoSimple, NodoDoble


# ==========================================
# 1. MATRIZ BIDIMENSIONAL DE CAMAS
# ==========================================

class MatrizCamas:

    def __init__(self, pisos, habitaciones):
        self.pisos = pisos
        self.habitaciones = habitaciones

        self.celdas = [
            [None for j in range(habitaciones)]
            for i in range(pisos)
        ]

    def asignar_cama(self, paciente):

        for i in range(self.pisos):
            for j in range(self.habitaciones):

                if self.celdas[i][j] is None:
                    self.celdas[i][j] = paciente
                    paciente.cama = f"P{i+1}-H{j+1}"
                    return True

        return False

    def liberar_cama(self, paciente):

        for i in range(self.pisos):
            for j in range(self.habitaciones):

                if self.celdas[i][j] is paciente:
                    self.celdas[i][j] = None
                    paciente.cama = None
                    return True

        return False

    def mostrar(self):

        print("\n===== MATRIZ DE CAMAS =====")

        for i in range(self.pisos):
            for j in range(self.habitaciones):

                paciente = self.celdas[i][j]

                if paciente is None:
                    print(f"[P{i+1}-H{j+1}: LIBRE]", end=" ")
                else:
                    print(
                        f"[P{i+1}-H{j+1}: {paciente.nombre}]",
                        end=" "
                    )

            print()


# ==========================================
# 2. LISTA SIMPLEMENTE ENLAZADA
# Bitacora de pacientes dados de alta
# ==========================================

class ListaSimple:

    def __init__(self):
        self.cabeza = None

    def insertar_inicio(self, dato):

        nuevo = NodoSimple(dato)
        nuevo.siguiente = self.cabeza
        self.cabeza = nuevo

    def insertar_final(self, dato):

        nuevo = NodoSimple(dato)

        if self.cabeza is None:
            self.cabeza = nuevo
            return

        actual = self.cabeza

        while actual.siguiente is not None:
            actual = actual.siguiente

        actual.siguiente = nuevo

    def buscar(self, clave):

        actual = self.cabeza

        while actual is not None:

            if actual.dato.paciente.id == clave:
                return actual.dato

            actual = actual.siguiente

        return None

    def mostrar(self):

        print("\n===== BITACORA DE ALTAS =====")

        actual = self.cabeza

        if actual is None:
            print("No hay altas registradas.")
            return

        while actual is not None:
            print(actual.dato)
            actual = actual.siguiente


# ==========================================
# 3. LISTA DOBLEMENTE ENLAZADA
# Pacientes internados
# ==========================================

class ListaDoble:

    def __init__(self):
        self.cabeza = None
        self.cola = None

    def insertar_final(self, dato):

        nuevo = NodoDoble(dato)

        if self.cabeza is None:
            self.cabeza = nuevo
            self.cola = nuevo
            return

        nuevo.anterior = self.cola
        self.cola.siguiente = nuevo
        self.cola = nuevo

    def buscar(self, clave):

        actual = self.cabeza

        while actual is not None:

            if actual.dato.id == clave:
                return actual.dato

            actual = actual.siguiente

        return None

    def eliminar(self, clave):

        actual = self.cabeza

        while actual is not None:

            if actual.dato.id == clave:

                if actual.anterior is not None:
                    actual.anterior.siguiente = actual.siguiente
                else:
                    self.cabeza = actual.siguiente

                if actual.siguiente is not None:
                    actual.siguiente.anterior = actual.anterior
                else:
                    self.cola = actual.anterior

                actual.siguiente = None
                actual.anterior = None

                return actual.dato

            actual = actual.siguiente

        return None

    def mostrar_adelante(self):

        print("\n===== PACIENTES INTERNADOS =====")

        actual = self.cabeza

        if actual is None:
            print("No hay pacientes internados.")
            return

        while actual is not None:
            print(actual.dato)
            actual = actual.siguiente

    def mostrar_atras(self):

        print("\n===== RECORRIDO INVERSO =====")

        actual = self.cola

        if actual is None:
            print("No hay pacientes internados.")
            return

        while actual is not None:
            print(actual.dato)
            actual = actual.anterior


# ==========================================
# 4. LISTA CIRCULAR
# Medicos de guardia
# ==========================================

class ListaCircular:

    def __init__(self):
        self.ultimo = None
        self.actual = None

    def insertar(self, dato):

        nuevo = NodoSimple(dato)

        if self.ultimo is None:
            nuevo.siguiente = nuevo
            self.ultimo = nuevo
            self.actual = nuevo

        else:
            nuevo.siguiente = self.ultimo.siguiente
            self.ultimo.siguiente = nuevo
            self.ultimo = nuevo

    def siguiente_medico(self):

        if self.actual is None:
            return None

        medico = self.actual.dato
        self.actual = self.actual.siguiente

        return medico

    def mostrar(self):

        print("\n===== MEDICOS DE GUARDIA =====")

        if self.ultimo is None:
            print("No hay medicos registrados.")
            return

        primero = self.ultimo.siguiente
        actual = primero

        while True:

            print(actual.dato)
            actual = actual.siguiente

            if actual is primero:
                break


# ==========================================
# 5. COLA FIFO
# Pacientes en urgencias
# ==========================================

class Cola:

    def __init__(self):
        self.frente = None
        self.final = None

    def is_empty(self):
        return self.frente is None

    def enqueue(self, dato):

        nuevo = NodoSimple(dato)

        if self.is_empty():
            self.frente = nuevo
            self.final = nuevo

        else:
            self.final.siguiente = nuevo
            self.final = nuevo

    def dequeue(self):

        if self.is_empty():
            return None

        dato = self.frente.dato

        self.frente = self.frente.siguiente

        if self.frente is None:
            self.final = None

        return dato

    def peek(self):

        if self.is_empty():
            return None

        return self.frente.dato

    def mostrar(self):

        print("\n===== COLA DE URGENCIAS =====")

        actual = self.frente

        if actual is None:
            print("No hay pacientes esperando.")
            return

        while actual is not None:
            print(actual.dato)
            actual = actual.siguiente


# ==========================================
# 6. PILA LIFO
# Inventario de insumos medicos
# ==========================================

class Pila:

    def __init__(self):
        self.cima = None

    def is_empty(self):
        return self.cima is None

    def push(self, dato):

        nuevo = NodoSimple(dato)
        nuevo.siguiente = self.cima
        self.cima = nuevo

    def pop(self):

        if self.is_empty():
            return None

        dato = self.cima.dato
        self.cima = self.cima.siguiente

        return dato

    def peek(self):

        if self.is_empty():
            return None

        return self.cima.dato

    def mostrar(self):

        print("\n===== INVENTARIO MEDICO =====")

        actual = self.cima

        if actual is None:
            print("Inventario vacio.")
            return

        while actual is not None:
            print(actual.dato)
            actual = actual.siguiente
