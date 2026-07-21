# ================================
# CLASE BASE
# ================================
# La clase Estudiante es la clase "mamá".
# Contiene atributos y métodos comunes para cualquier estudiante.
class Estudiante:
    def __init__(self, nombre, matricula, carrera, promedio):
        self.nombre = nombre
        self.matricula = matricula
        self.carrera = carrera
        self.promedio = promedio

    def mostrar_info(self):
        # Método común que será reutilizado por las clases hijas
        print(f"Nombre: {self.nombre}")
        print(f"Matrícula: {self.matricula}")
        print(f"Carrera: {self.carrera}")
        print(f"Promedio: {self.promedio}")


# ================================
# CLASE HIJA 1: EstudianteBecado
# ================================
# Esta clase hereda de Estudiante.
# Representa a un estudiante que tiene beca.
# Agrega atributos nuevos y sobrescribe un método.
class EstudianteBecado(Estudiante):

    def __init__(self, nombre, matricula, carrera, promedio, tipo_beca, porcentaje_beca):
        # Llamamos al constructor de la clase base (mamá)
        super().__init__(nombre, matricula, carrera, promedio)

        # Atributos exclusivos de esta subclase
        self.tipo_beca = tipo_beca
        self.porcentaje_beca = porcentaje_beca

    # MÉTODO SOBRESCRITO:
    # Este método reemplaza al método mostrar_info de la clase base
    def mostrar_info(self):
        super().mostrar_info()  # Llama al método de la clase base
        print(f"Tipo de beca: {self.tipo_beca}")
        print(f"Porcentaje de beca: {self.porcentaje_beca}%")

    # MÉTODO EXCLUSIVO DE LA SUBCLASE
    def calcular_beca(self, colegiatura):
        monto = colegiatura * (self.porcentaje_beca / 100)
        print(f"Monto de beca: {monto}")
        return monto


# ================================
# CLASE HIJA 2: EstudianteForaneo
# ================================
# Esta clase también hereda de Estudiante.
# Representa a un estudiante que vive fuera de su ciudad de origen.
# Agrega atributos nuevos y sobrescribe un método.
class EstudianteForaneo(Estudiante):

    def __init__(self, nombre, matricula, carrera, promedio, ciudad_origen, residencia_actual):
        # Reutilizamos el constructor de la clase base
        super().__init__(nombre, matricula, carrera, promedio)

        # Atributos exclusivos de esta subclase
        self.ciudad_origen = ciudad_origen
        self.residencia_actual = residencia_actual

    # MÉTODO SOBRESCRITO:
    # Reemplaza mostrar_info para agregar datos de residencia
    def mostrar_info(self):
        super().mostrar_info()  # Llama al método de la clase base
        print(f"Ciudad de origen: {self.ciudad_origen}")
        print(f"Residencia actual: {self.residencia_actual}")

    # MÉTODO EXCLUSIVO DE LA SUBCLASE
    def es_foraneo(self):
        return self.ciudad_origen != self.residencia_actual




