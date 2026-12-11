
from modelos import Paciente, Alta, Insumo, Medico

from estructuras import (
    MatrizCamas,
    ListaSimple,
    ListaDoble,
    ListaCircular,
    Cola,
    Pila
)

from ordenamiento import burbuja_por_id, seleccion_por_prioridad


# ==========================================
# INICIALIZAR ESTRUCTURAS
# ==========================================

camas = MatrizCamas(2, 3)

urgencias = Cola()
internados = ListaDoble()
medicos = ListaCircular()
insumos = Pila()
altas = ListaSimple()

siguiente_id = 109


# ==========================================
# DATOS PRECARGADOS
# ==========================================

def cargar_datos():

    # 8 pacientes de prueba

    urgencias.enqueue(
        Paciente(101, "Ana Lopez", "Fiebre alta", 2)
    )

    urgencias.enqueue(
        Paciente(102, "Carlos Perez", "Dolor toracico", 1)
    )

    urgencias.enqueue(
        Paciente(103, "Maria Torres", "Fractura", 2)
    )

    urgencias.enqueue(
        Paciente(104, "Jose Ramirez", "Revision general", 3)
    )

    urgencias.enqueue(
        Paciente(105, "Laura Gomez", "Dificultad respiratoria", 1)
    )

    urgencias.enqueue(
        Paciente(106, "Pedro Sanchez", "Deshidratacion", 2)
    )

    urgencias.enqueue(
        Paciente(107, "Sofia Diaz", "Herida leve", 3)
    )

    urgencias.enqueue(
        Paciente(108, "Luis Hernandez", "Dolor abdominal", 2)
    )

    # Medicos de guardia

    medicos.insertar(
        Medico(1, "Fernanda Ruiz", "Urgencias")
    )

    medicos.insertar(
        Medico(2, "Roberto Silva", "Medicina interna")
    )

    medicos.insertar(
        Medico(3, "Elena Cruz", "Cirugia")
    )

    # Inventario inicial

    insumos.push(Insumo("Gasas", 50))
    insumos.push(Insumo("Guantes", 30))
    insumos.push(Insumo("Vendas", 20))


# ==========================================
# REGISTRAR PACIENTE
# ==========================================

def registrar_paciente():

    global siguiente_id

    nombre = input("Nombre del paciente: ").strip()

    if not nombre:
        print("El nombre no puede estar vacio.")
        return

    motivo = input("Motivo de ingreso: ").strip()

    if not motivo:
        print("El motivo no puede estar vacio.")
        return

    print("\nPrioridad:")
    print("1. Critica")
    print("2. Urgente")
    print("3. Estable")

    try:

        prioridad = int(input("Selecciona prioridad: "))

        if prioridad not in (1, 2, 3):
            print("Prioridad incorrecta.")
            return

        paciente = Paciente(
            siguiente_id,
            nombre,
            motivo,
            prioridad
        )

        urgencias.enqueue(paciente)

        print("\nPaciente registrado correctamente.")
        print("ID asignado:", siguiente_id)

        siguiente_id += 1

    except ValueError:
        print("Debes ingresar un numero valido.")


# ==========================================
# ATENDER PACIENTE
# ==========================================

def atender_paciente():

    if urgencias.is_empty():
        print("No hay pacientes esperando.")
        return

    paciente = urgencias.peek()

    # Verificar que exista una cama disponible

    if not camas.asignar_cama(paciente):
        print("No hay camas disponibles.")
        return

    paciente = urgencias.dequeue()

    # Asignar medico de forma circular

    medico = medicos.siguiente_medico()

    if medico is None:
        camas.liberar_cama(paciente)
        urgencias.enqueue(paciente)
        print("No hay medicos disponibles.")
        return

    paciente.medico = medico.nombre

    # Agregar a la lista doble

    internados.insertar_final(paciente)

    print("\n===== PACIENTE ATENDIDO =====")
    print(paciente)
    print("Medico asignado:", medico)


# ==========================================
# DAR DE ALTA
# ==========================================

def dar_alta():

    try:

        identificador = int(
            input("ID del paciente: ")
        )

    except ValueError:
        print("ID invalido.")
        return

    paciente = internados.buscar(identificador)

    if paciente is None:
        print("Paciente no encontrado.")
        return

    diagnostico = input(
        "Diagnostico de alta: "
    ).strip()

    if not diagnostico:
        print("Debes escribir el diagnostico.")
        return

    # Eliminar de la lista doble

    paciente = internados.eliminar(identificador)

    # Liberar cama

    camas.liberar_cama(paciente)

    # Pasar a la lista simple

    registro = Alta(paciente, diagnostico)

    altas.insertar_final(registro)

    print("\nAlta registrada correctamente.")
    print("La cama quedo disponible.")


# ==========================================
# BUSCAR PACIENTE
# ==========================================

def buscar_paciente():

    try:

        identificador = int(
            input("ID del paciente: ")
        )

    except ValueError:
        print("ID invalido.")
        return

    paciente = internados.buscar(identificador)

    if paciente is None:
        print("Paciente no encontrado.")

    else:
        print("\nPaciente encontrado:")
        print(paciente)


# ==========================================
# AGREGAR INSUMOS
# ==========================================

def agregar_insumo():

    nombre = input("Nombre del insumo: ").strip()

    if not nombre:
        print("Nombre invalido.")
        return

    try:

        cantidad = int(input("Cantidad: "))

        if cantidad <= 0:
            print("La cantidad debe ser mayor que cero.")
            return

        insumos.push(
            Insumo(nombre, cantidad)
        )

        print("Insumo agregado correctamente.")

    except ValueError:
        print("Cantidad invalida.")


# ==========================================
# RETIRAR INSUMOS
# ==========================================

def retirar_insumo():

    insumo = insumos.pop()

    if insumo is None:
        print("No hay insumos disponibles.")

    else:
        print("\nInsumo retirado:")
        print(insumo)


# ==========================================
# REPORTES Y ORDENAMIENTOS
# ==========================================

def reportes():

    while True:

        print("\n===== REPORTES =====")
        print("1. Ordenar por ID (Burbuja)")
        print("2. Ordenar por prioridad (Seleccion)")
        print("3. Mostrar internados")
        print("0. Regresar")

        opcion = input("Selecciona: ")

        if opcion == "1":

            burbuja_por_id(internados)

            print("\nOrdenados por ID:")
            internados.mostrar_adelante()

        elif opcion == "2":

            seleccion_por_prioridad(internados)

            print("\nOrdenados por prioridad:")
            internados.mostrar_adelante()

        elif opcion == "3":

            internados.mostrar_adelante()

        elif opcion == "0":
            break

        else:
            print("Opcion incorrecta.")


# ==========================================
# MENU PRINCIPAL
# ==========================================

def menu():

    while True:

        print("\n")
        print("=" * 48)
        print("             HOSPITAL REGIONAL")
        print("               HOSPITALSYSTEM")
        print("=" * 48)

        print("1. Registrar paciente")
        print("2. Mostrar cola de urgencias")
        print("3. Atender siguiente paciente")
        print("4. Mostrar matriz de camas")
        print("5. Mostrar pacientes internados")
        print("6. Recorrer internados al reves")
        print("7. Buscar paciente")
        print("8. Dar de alta")
        print("9. Mostrar medicos de guardia")
        print("10. Mostrar inventario")
        print("11. Agregar insumo")
        print("12. Retirar insumo")
        print("13. Mostrar bitacora de altas")
        print("14. Reportes y ordenamientos")
        print("0. Salir")

        print("=" * 48)

        opcion = input("Selecciona una opcion: ")

        try:

            if opcion == "1":
                registrar_paciente()

            elif opcion == "2":
                urgencias.mostrar()

            elif opcion == "3":
                atender_paciente()

            elif opcion == "4":
                camas.mostrar()

            elif opcion == "5":
                internados.mostrar_adelante()

            elif opcion == "6":
                internados.mostrar_atras()

            elif opcion == "7":
                buscar_paciente()

            elif opcion == "8":
                dar_alta()

            elif opcion == "9":
                medicos.mostrar()

            elif opcion == "10":
                insumos.mostrar()

            elif opcion == "11":
                agregar_insumo()

            elif opcion == "12":
                retirar_insumo()

            elif opcion == "13":
                altas.mostrar()

            elif opcion == "14":
                reportes()

            elif opcion == "0":
                print("Gracias por utilizar HospitalSystem.")
                break

            else:
                print("Opcion no valida.")

        except Exception as error:
            print("Ocurrio un error:", error)


# ==========================================
# EJECUCION DEL PROGRAMA
# ==========================================

if __name__ == "__main__":

    cargar_datos()

    menu()
