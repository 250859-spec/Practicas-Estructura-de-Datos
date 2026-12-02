class Estacion:
    def __init__(self, nombre):
        self.nombre = nombre
        self.sig = None    #Estacion siguiente
        self.ant = None    #Estacion anterior


class LineaMetro:
    def __init__(self):
        self.cabeza = None
        self.actual = None   #Posicion actual del tren

    def agregar_estacion(self, nombre):
        nueva = Estacion(nombre)
        if not self.cabeza:
            self.cabeza = nueva
            self.actual = nueva
            print(f"🚆 Tren iniciado en la terminal: {self.actual.nombre}")
            return

        #Recorrer hasta la última estación
        temp = self.cabeza
        while temp.sig:
            temp = temp.sig


        #Conexión en ambas direcciones
        temp.sig = nueva
        nueva.ant = temp
        print(f"📍 Estación agregada: {nombre}")

    def avanzar(self):
        if self.actual and self.actual.sig:
            self.actual = self.actual.sig
            print(f"➡️ Avanzado a: {self.actual.nombre}")
        else:
            print("🔴 Llegaste a la estación final de la línea")

    def retroceder(self):
        if self.actual and self.actual.sig:
            self.actual = self.actual.sig
            print(f"⬅️ Retrocediendo a: {self.actual.nombre}")
        else:
            print("🔴 Esta es la primera estación de la línea")


#-- USO DEL METRO --
metro = LineaMetro()

#Crear la linea del metro
metro.agregar_estacion("Estación Central")
metro.agregar_estacion("Estación Universidad")
metro.agregar_estacion("Estación Aeropuerto")

#MOVER EL TREN
metro.avanzar()    #Avanza a: Estación Universidad
metro.avanzar()    #Avanza a: Estación Aeropuerto
metro.avanzar()    #Avisa que llego a la estacion final

metro.retroceder()   #Retrocede a: Estación Universidad
