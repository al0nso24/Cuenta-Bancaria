class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto_depo):
        self.saldo += monto_depo
        print(f"Se depositaron: S/.{monto_depo}")


    def retirar(self, monto_retiro):
        if monto_retiro <= self.saldo:
            self.saldo -= monto_retiro
            print(f"Se retiraron: S/.{monto_retiro}")
        else:
            print("No hay suficiente saldo para retirar en esta cuenta.")

    def ver_saldo(self):
        print(f"Saldo actual: S/.{self.saldo}")


titular = input("Ingresa tu nombre: ")
saldo = float(input("Ingresa tu saldo inicial: "))

c = CuentaBancaria(titular, saldo)

while True:
    print("Menú")
    print("1. Depositar")
    print("2. Retirar")
    print("3. Ver saldo")
    print("4. Salir")

    opcion = int(input("Elige la opción que deseas realizar: "))

    if opcion == 1:
        monto_depo = float(input("Cuánto quieres depositar? "))
        c.depositar(monto_depo)
    elif opcion == 2:
        monto_retiro = float(input("Cuánto quieres retirar? "))
        c.retirar(monto_retiro)
    elif opcion == 3:
        c.ver_saldo()
    elif opcion == 4:
        print("Gracias por usar este sistema bancario.")
        break
    else:
        print("Opción inválida, vuelve a intentar.")