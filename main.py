# main.py

from estudiante import Estudiante

def main():
    """
    Función principal del programa.
    """

    # Crear objetos Estudiante
    estudiante1 = Estudiante("Ana", 20, 85.5)
    estudiante2 = Estudiante("Luis", 19, 65.0)

    # Mostrar información
    print("Información del estudiante 1:")
    estudiante1.mostrar_info()
    print()

    print("Información del estudiante 2:")
    estudiante2.mostrar_info()
    print()

    # Ver si están aprobados
    print(f"{estudiante1.nombre} aprobado?: {estudiante1.es_aprobado()}")
    print(f"{estudiante2.nombre} aprobado?: {estudiante2.es_aprobado()}")

if __name__ == "__main__":
    main()
