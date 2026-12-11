
# ==========================================
# ORDENAMIENTO BURBUJA
# Ordenar por ID
# ==========================================

def burbuja_por_id(lista):

    actual = lista.cabeza

    while actual is not None:

        siguiente = actual.siguiente

        while siguiente is not None:

            if actual.dato.id > siguiente.dato.id:

                temporal = actual.dato
                actual.dato = siguiente.dato
                siguiente.dato = temporal

            siguiente = siguiente.siguiente

        actual = actual.siguiente


# ==========================================
# ORDENAMIENTO POR SELECCION
# Ordenar por prioridad
# ==========================================

def seleccion_por_prioridad(lista):

    actual = lista.cabeza

    while actual is not None:

        mejor = actual
        siguiente = actual.siguiente

        while siguiente is not None:

            if siguiente.dato.prioridad < mejor.dato.prioridad:
                mejor = siguiente

            siguiente = siguiente.siguiente

        temporal = actual.dato
        actual.dato = mejor.dato
        mejor.dato = temporal

        actual = actual.siguiente
