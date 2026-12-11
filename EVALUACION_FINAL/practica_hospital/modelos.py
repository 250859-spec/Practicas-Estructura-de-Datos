
# ==========================================
# MODELOS DEL HOSPITAL REGIONAL
# ==========================================

class Paciente:
    def __init__(self, identificador, nombre, motivo, prioridad):
        self.id = identificador
        self.nombre = nombre
        self.motivo = motivo
        self.prioridad = prioridad
        self.cama = None
        self.medico = None

    def __str__(self):
        niveles = {
            1: "CRITICA",
            2: "URGENTE",
            3: "ESTABLE"
        }

        return (
            f"ID: {self.id} | "
            f"Nombre: {self.nombre} | "
            f"Motivo: {self.motivo} | "
            f"Prioridad: {niveles[self.prioridad]} | "
            f"Cama: {self.cama} | "
            f"Medico: {self.medico}"
        )


class Medico:
    def __init__(self, identificador, nombre, especialidad):
        self.id = identificador
        self.nombre = nombre
        self.especialidad = especialidad

    def __str__(self):
        return f"{self.nombre} - {self.especialidad}"


class Alta:
    def __init__(self, paciente, diagnostico):
        self.paciente = paciente
        self.diagnostico = diagnostico

    def __str__(self):
        return (
            f"Paciente: {self.paciente.nombre} | "
            f"Diagnostico: {self.diagnostico}"
        )


class Insumo:
    def __init__(self, nombre, cantidad):
        self.nombre = nombre
        self.cantidad = cantidad

    def __str__(self):
        return f"{self.nombre} | Cantidad: {self.cantidad}"
