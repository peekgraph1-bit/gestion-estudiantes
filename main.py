from estudiante import Estudiante, EstudianteBecado, EstudianteForaneo

def main():
    """
    Función principal del programa.
    """

    # ================================
    # PROBAR CLASE BASE
    # ================================
    estudiante1 = Estudiante("Ana", "A001", "Ingeniería", 85.5)
    estudiante2 = Estudiante("Luis", "B002", "Arquitectura", 65.0)

    print("=== Estudiante 1 (Clase base) ===")
    estudiante1.mostrar_info()
    print()

    print("=== Estudiante 2 (Clase base) ===")
    estudiante2.mostrar_info()
    print()

    # ================================
    # PROBAR CLASE HIJA: EstudianteBecado
    # ================================
    print("=== Estudiante Becado ===")
    est_becado = EstudianteBecado("María", "C003", "Diseño", 90.0, "Académica", 50)
    est_becado.mostrar_info()
    est_becado.calcular_beca(10000)
    print()

    # ================================
    # PROBAR CLASE HIJA: EstudianteForaneo
    # ================================
    print("=== Estudiante Foráneo ===")
    est_foraneo = EstudianteForaneo("Pedro", "D004", "Contaduría", 88.0, "Monterrey", "Guadalajara")
    est_foraneo.mostrar_info()
    print("¿Es foráneo?", "Sí" if est_foraneo.es_foraneo() else "No")

if __name__ == "__main__":
    main()


