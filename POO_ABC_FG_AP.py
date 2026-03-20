from abc import ABC, abstractmethod
import math

# CLASE ABSTRACTA - Define una plantilla que no puede ser instanciada directamente
class FiguraGeometrica(ABC):  # HERENCIA: FiguraGeometrica hereda de ABC (clase abstracta base)
    # CONSTRUCTOR - Método especial que se ejecuta al crear una instancia
    # (Aunque en la clase abstracta no hay constructor explícito, las hijas lo tendrán)
    
    # INTERFAZ / MÉTODOS ABSTRACTOS - Definen el contrato que las clases hijas deben implementar
    @abstractmethod
    def calcular_area(self):  # MÉTODO abstracto
        pass

    @abstractmethod
    def calcular_perimetro(self):  # MÉTODO abstracto
        pass
    
    @abstractmethod
    def __str__(self):  # MÉTODO abstracto - Sobrecarga del método especial __str__
        """Para imprimir los datos de la FiguraGeometrica de forma legible."""
        pass

# CLASE CONCRETA - Implementa la clase abstracta
class TrianguloEquilatero(FiguraGeometrica):  # HERENCIA: TrianguloEquilatero hereda de FiguraGeometrica
    # ATRIBUTOS DE INSTANCIA (ENCAPSULACIÓN por convención - atributos públicos pero controlados)
    def __init__(self, lado):  # CONSTRUCTOR - Inicializa los atributos
        self.lado = lado  # ATRIBUTO de instancia
    
    # MÉTODOS DE INSTANCIA - Implementación de los métodos abstractos (SOBRECARGA)
    def calcular_area(self):  # MÉTODO - Implementación concreta (SOBRECARGA del método abstracto)
        return (math.sqrt(3) / 4) * (self.lado ** 2)

    def calcular_perimetro(self):  # MÉTODO - Implementación concreta (SOBRECARGA del método abstracto)
        return 3 * self.lado

    def __str__(self):  # MÉTODO - SOBRECARGA del método __str__ de la clase object
        return f"Triángulo Equilátero [Lado: {self.lado:.2f}] -> Área: {self.calcular_area():.2f}, Perímetro: {self.calcular_perimetro():.2f}"

class Circulo(FiguraGeometrica):  # HERENCIA
    def __init__(self, radio):  # CONSTRUCTOR
        self.radio = radio  # ATRIBUTO de instancia

    # MÉTODOS - Implementación de la INTERFAZ definida en la clase abstracta
    def calcular_area(self):  # MÉTODO - SOBRECARGA
        return math.pi * (self.radio ** 2)

    def calcular_perimetro(self):  # MÉTODO - SOBRECARGA
        return 2 * math.pi * self.radio

    def __str__(self):  # MÉTODO - SOBRECARGA
        return f"Círculo [Radio: {self.radio:.2f}] -> Área: {self.calcular_area():.2f}, Perímetro: {self.calcular_perimetro():.2f}"

class Cuadrado(FiguraGeometrica):  # HERENCIA
    def __init__(self, lado):  # CONSTRUCTOR
        self.lado = lado  # ATRIBUTO de instancia

    def calcular_area(self):  # MÉTODO - SOBRECARGA
        return self.lado ** 2

    def calcular_perimetro(self):  # MÉTODO - SOBRECARGA
        return 4 * self.lado

    def __str__(self):  # MÉTODO - SOBRECARGA
        return f"Cuadrado [Lado: {self.lado:.2f}] -> Área: {self.calcular_area():.2f}, Perímetro: {self.calcular_perimetro():.2f}"

class Rectangulo(FiguraGeometrica):  # HERENCIA
    def __init__(self, base, altura):  # CONSTRUCTOR
        # ATRIBUTOS de instancia (ENCAPSULACIÓN - atributos públicos)
        self.base = base
        self.altura = altura

    def calcular_area(self):  # MÉTODO - SOBRECARGA
        return self.base * self.altura

    def calcular_perimetro(self):  # MÉTODO - SOBRECARGA
        return 2 * (self.base + self.altura)

    def __str__(self):  # MÉTODO - SOBRECARGA
        return f"Rectángulo [Base: {self.base:.2f}, Altura: {self.altura:.2f}] -> Área: {self.calcular_area():.2f}, Perímetro: {self.calcular_perimetro():.2f}"

# MÉTODO ESTÁTICO - No pertenece a una instancia sino a la clase
def menu():
    # ATRIBUTO - Variable local (no es atributo de clase, solo variable en ámbito de función)
    FigurasGeometricas_ingresadas = []  # Lista que almacena instancias (polimorfismo)
    
    while True:
        print("\n--- Menú de Figuras Geométricas ---")
        print("1. Triángulo Equilátero")
        print("2. Círculo")
        print("3. Cuadrado")
        print("4. Rectángulo")
        print("5. Mostrar todas las Figuras Geometricas y salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "5":
            print("\n--- Listado de Figuras Geometricas Ingresadas ---")
            if not FigurasGeometricas_ingresadas:
                print("No se ingresaron Figuras Geometricas.")
            # POLIMORFISMO - Cada objeto responde a __str__ según su clase
            for f in FigurasGeometricas_ingresadas:
                print(f)
            break

        try:
            if opcion == "1":
                l = float(input("Ingrese el lado del triángulo: "))
                # INSTANCIACIÓN - Creación de objetos usando el CONSTRUCTOR
                FigurasGeometricas_ingresadas.append(TrianguloEquilatero(l))
            elif opcion == "2":
                r = float(input("Ingrese el radio del círculo: "))
                FigurasGeometricas_ingresadas.append(Circulo(r))  # INSTANCIACIÓN
            elif opcion == "3":
                l = float(input("Ingrese el lado del cuadrado: "))
                FigurasGeometricas_ingresadas.append(Cuadrado(l))  # INSTANCIACIÓN
            elif opcion == "4":
                b = float(input("Ingrese la base: "))
                h = float(input("Ingrese la altura: "))
                FigurasGeometricas_ingresadas.append(Rectangulo(b, h))  # INSTANCIACIÓN
            else:
                print("Opción no válida.")
        except ValueError:
            print("Error: Por favor ingrese solo números.")

if __name__ == "__main__":
    menu()