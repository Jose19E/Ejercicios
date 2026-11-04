class BilleteraDigityal:
    def __init__(self, propietario, saldo, limite_diario):
        self.propietario = propietario
        self._saldo = saldo
        self._limite_diario = limite_diario
        self._gastado_hoy = 0
        self._compras_exitosas = 0

    @property
    def saldo(self):
        return self._saldo

    #Gettter
    @property
    def limite_diario(self):
        return self._limite_diario

    #setter
    @limite_diario.setter
    def limite_diario(self, nuevolimite):
        if 50000 <= nuevolimite <= 500000:
            self.limite_diario = nuevolimite
        else:
            print( "cantidad invalida")

    def recargar(self, monto):
        if monto > 0:
            self._saldo += monto
            return True
        elif monto >1000000:
            return False

    def comprar(self, valor):
        if valor <=0:
            print("Error debe ser mayor que 0")
        elif self._gastado_hoy + valor> self.limite_diario:
            print("Error supera el limite de gasto diario")
        elif self.saldo < valor:
            print("Error saldo insuficiente")
        self.saldo -= valor
        self._gastado_hoy += valor
        print("compra realizada")   