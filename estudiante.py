# estudiante.py

class Estudiante:
    """
    Clase que representa a un estudiante.
    """

    def __init__(self, nombre, edad, promedio):
        """
        Constructor de la clase Estudiante.
        """
        self.nombre = nombre
        self.edad = edad
        self.promedio = promedio

    def mostrar_info(self):
        """
        Muestra la información del estudiante.
        """
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")
        print(f"Promedio: {self.promedio}")

    def es_aprobado(self):
        """
        Devuelve True si el promedio es mayor o igual a 70.
        """
        return self.promedio >= 70
