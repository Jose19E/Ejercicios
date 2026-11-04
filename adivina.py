import random

class Jugador:
    def __init__(self, nombre: str, vidas: int):
        self.nombre = nombre
        self.vidas = vidas

    def perder_vida(self):
        self.vidas -= 1
        print(f"Incorrecto te quedan {self.vidas} vidas.")

    def esta_vivo(self) -> bool:
        return self.vidas > 0


class JuegoAdivinanza:
    def __init__(self, limite_maximo: int, vidas: int):
        self.numero_secreto = random.randint(1, limite_maximo)
        self.limite_maximo = limite_maximo
        self.jugador = None
        self.cantidad_vidas = vidas

    def jugar(self):
        nombre = input("Ingresa tu nombre de jugador: ")
        self.jugador = Jugador(nombre, self.cantidad_vidas)

        print(f"Bienvenido: {self.jugador.nombre}")
        print(f"Estoy pensando en un numero entre 1 y {self.limite_maximo}.")

        while self.jugador.esta_vivo():
            intento = int(input("Cual es el numero?: "))

            if intento == self.numero_secreto:
                print(f"Felicidades {self.jugador.nombre} Adivinaste el numero {self.numero_secreto}")
                return

            elif intento < self.numero_secreto:
                print("El número secreto es mayor.")
                self.jugador.perder_vida()
            else:
                print("El numero secreto es menor.")
                self.jugador.perder_vida()

        print(f" Fin del juego, te quedaste sin vidas, el número era {self.numero_secreto}.")

if __name__ == "__main__":

    partida = JuegoAdivinanza(limite_maximo=20, vidas=5)
    partida.jugar()