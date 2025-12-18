from enum import Enum

class TipoVehiculo(Enum):
    MOTO = 'moto'
    CARRO = 'carro'
    CAMIONETA = 'camioneta'

class Vehiculo:
    def __init__(self, placa, tipo, hora, minutos) -> None:
        self.placa = placa
        self.tipo = tipo
        self.hora = hora
        self.minutos = minutos
        self.valor_a_pagar = 0

    def calcular_valor_a_pagar(self):
        valor_minutos = {
            TipoVehiculo.MOTO: 1000,
            TipoVehiculo.CARRO: 1300,
            TipoVehiculo.CAMIONETA: 1500
        }.get(self.tipo, 0)

        tiempo = self.hora * 60 + self.minutos
        self.valor_a_pagar = tiempo * valor_minutos

    def __str__(self) -> str:
        return f"Placa: {self.placa}, Tipo: {self.tipo.value}, Hora: {self.hora}, Minutos: {self.minutos}, Valor a pagar: {self.valor_a_pagar}"

class Parqueadero:
    def __init__(self, total_puestos) -> None:
        self.total_puestos = total_puestos
        self.puestos_disponibles = total_puestos
        self.vehiculos = []
        self.run()

    def run(self):
        while True:
            self.mostrar_puestos_disponibles()
            if self.puestos_disponibles == 0:
                print("El parqueadero está lleno.")
                break

            tipo = self.obtener_tipo_vehiculo()
            placa = self.obtener_placa()
            horas = self.obtener_tiempo("horas")
            minutos = self.obtener_tiempo("minutos")

            vehiculo = Vehiculo(placa, tipo, horas, minutos)
            vehiculo.calcular_valor_a_pagar()
            self.vehiculos.append(vehiculo)
            self.puestos_disponibles -= 1

            print(vehiculo)

            if not self.desea_ingresar_mas_vehiculos():
                break

    def mostrar_puestos_disponibles(self):
        print(f"Puestos disponibles: {self.puestos_disponibles}/{self.total_puestos}")

    def obtener_tipo_vehiculo(self):
        while True:
            try:
                tipo = int(input("Ingrese el tipo de vehiculo |1 - moto | 2 - carro | 3 - camioneta |: "))
                if tipo in (1, 2, 3):
                    return {
                        1: TipoVehiculo.MOTO,
                        2: TipoVehiculo.CARRO,
                        3: TipoVehiculo.CAMIONETA
                    }[tipo]
                else:
                    print("ERROR: Selección no válida. Intente de nuevo.")
            except ValueError:
                print("ERROR: Ingrese un número válido.")

    def obtener_placa(self):
        while True:
            placa = input("Ingrese la placa del vehiculo: ").strip()
            if placa:
                return placa
            else:
                print("ERROR: La placa no puede estar vacía.")

    def obtener_tiempo(self, tipo_tiempo):
        while True:
            try:
                tiempo = int(input(f"Ingrese las {tipo_tiempo} del vehiculo: "))
                if tiempo >= 0:
                    return tiempo
                else:
                    print(f"ERROR: Las {tipo_tiempo} no pueden ser negativas.")
            except ValueError:
                print(f"ERROR: Ingrese un número válido para las {tipo_tiempo}.")

    def desea_ingresar_mas_vehiculos(self):
        while True:
            try:
                otro_vehiculo = int(input("Desea ingresar mas vehiculos? | 1 - SI | 2 - NO |: "))
                if otro_vehiculo in (1, 2):
                    return otro_vehiculo == 1
                else:
                    print("ERROR: Selección no válida. Intente de nuevo.")
            except ValueError:
                print("ERROR: Ingrese un número válido.")

if __name__ == "__main__":
    total_puestos = int(input("Ingrese el número total de puestos en el parqueadero: "))
    Parqueadero(total_puestos)
