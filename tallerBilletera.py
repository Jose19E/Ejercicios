class BilleteraDigital:

    def __init__(self, propietario, saldo, limite_diario):
        self.propietario = propietario
        self._saldo = saldo
        self._limite_diario = limite_diario
        self._gastado_hoy = 0
        self._compras_exitosas = 0

    # getter
    @property
    def saldo(self):
        return self._saldo

    # getter
    @property
    def limite_diario(self):
        return self._limite_diario

    #setter 
    @limite_diario.setter
    def limite_diario(self, nuevo_limite):
        if 50000 <= nuevo_limite <= 500000:
            self._limite_diario = nuevo_limite

    # recarga
    def recargar(self, monto):
        if monto > 0 and monto <= 1000000:
            self._saldo += monto
            return True

        return False

    # Comprar
    def comprar(self, valor):

        if not self.puede_comprar(valor):
            return False

        if valor >= 100000:
            valor = valor * 0.90

        self._saldo -= valor
        self._gastado_hoy += valor
        self._compras_exitosas += 1

        if self._compras_exitosas % 3 == 0:
            self._saldo += 10000

        return True

    # Saber si puede comprar
    def puede_comprar(self, valor):

        if valor <= 0:
            return False

        if valor >= 100000:
            valor = valor * 0.90

        if valor > self._saldo:
            return False

        if self._gastado_hoy + valor > self._limite_diario:
            return False

        return True


    # estado
    def estado(self):

        porcentaje = (self._gastado_hoy / self._limite_diario) * 100

        if porcentaje < 50:
            return "NORMAL"
        elif porcentaje < 80:
            return "PRECAUCIÓN"
        elif porcentaje < 100:
            return "CERCA DEL LÍMITE"
        else:
            return "LÍMITE ALCANZADO"

    def nuevo_dia(self):
        self._gastado_hoy = 0
        self._compras_exitosas = 0


# Prueba con laura

billetera = BilleteraDigital("Laura",300000,250000)

billetera.comprar(50000)
billetera.comprar(120000)
billetera.comprar(40000)

print("Saldo disponible:", billetera.saldo)
print("Dinero gastado hoy:", billetera._gastado_hoy)
print("Compras exitosas:", billetera._compras_exitosas)
print("Estado:", billetera.estado())

print("Compra de 300000:", billetera.comprar(300000))


# Jonathan criollo- David saavedra - Jose espinosas