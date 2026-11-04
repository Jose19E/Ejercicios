class vehiculo:
    def __init__(self, placa,marca):
        self.placa = placa
        self.marca = marca

    def mostrar(self):
        print(f"Informacion Vehiculo: PLACA {self.placa} ({self.marca})")

class Automovil(vehiculo):
    def dibujar(self):
        print("       ______")
        print("      /|_||_\\`.__")
        print("     (   _    _ _\\")
        print("=====`-(_)--(_)-'=========")


class Motocicleta(vehiculo):
    def dibujar(self):
        print("  __  ")
        print(" _//_\\_ ")
        print("(_/____)")
        print(" *    * ")

class Camion(vehiculo):
    def dibujar(self):
        print("  __________________       ")
        print(" /                  |_____ ")
        print("|   Python Truck    |     \\")
        print("|___________________|______)")
        print("   *   *               *   * ")

a = Automovil("GDP443", "MACLAREN")
m = Motocicleta("NEW09Y", "KAWASAKY")
c = Camion("FDH798", "FOTON")

a.mostrar()
a.dibujar()
print("======================")
m.mostrar()
m.dibujar()
print("======================")
c.mostrar()
c.dibujar()