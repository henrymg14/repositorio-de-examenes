class Empleado:
    def __init__(self, nombre, edad, sueldo):
        self.nombre = nombre
        self.edad = edad
        self.sueldo = sueldo
        self.nacionalidad = "peruana"

    def solicitar_nombre(self):
        return print("Mi nombre es {}".format(self.nombre))

    def solicitar_edad(self):
        return print("Tengo {} años".format(self.edad))

    def cumpleanos(self):
        self.edad += 1
        return  print("¡Feliz cumpleaños! Ahora tienes {} años".format(self.edad))


    def aumentoSueldo(self):
        self.sueldo *= 1.30
        return  print("El nuevo sueldo será: S/.{}".format(f'{self.sueldo: .2f}'))
    def prediccion(self, anio):
        anio_actual = 2025  # Asumimos que el año actual es 2025
        if anio < anio_actual:
            return print("No es posible realizar la operación: el año ingresado es menor al actual"
)
        anios_transcurridos = anio - anio_actual
        edad_futura = self.edad + anios_transcurridos
        return print("En el año {} tendrá {} años".format(anio,edad_futura))



class Persona(Empleado):
    def __init__(self, nombre, edad, sueldo):
        super().__init__(nombre, edad, sueldo)
        self.saldo = sueldo  # Inicializamos el saldo con el sueldo

    def mostrar_saldo(self):

        return print("Saldo actual de {}: S/.{} ".format(self.nombre, f'{self.saldo:.2f}'))

    def transferencia(self, monto, destinatario):
        if self.saldo < monto:
            print("Saldo insuficiente")
            return False

        self.saldo -= monto
        destinatario.saldo += monto
        print("Transferencia exitosa: S/.{} enviado a: {}".format(f'{monto:.2f}', destinatario.nombre))
        return True


# Instanciando empleados
empleado1 = Empleado("Maria Cardenas", 28, 2800)
empleado2 = Empleado("Jose García", 33, 3750)

# Aplicando aumento de sueldo
print("\n--- Aumento de sueldo ---")
print(empleado1.aumentoSueldo())
print(empleado2.aumentoSueldo())

# Probando metodo de prediccion de año
print("\n--- Predicción de edad ---")
print(empleado1.prediccion(2035))
print(empleado1.prediccion(2022))  # Año menor al actual

# Probando herencia y transferencias
print("\n--- Transferencias entre personas ---")
persona1 = Persona("Richard López", 32, 3300)
persona2 = Persona("Ana Santisteban", 25, 1800)

print(persona1.mostrar_saldo())
print(persona2.mostrar_saldo())

# Transferencia exitosa
persona1.transferencia(300, persona2)
print(persona1.mostrar_saldo())
print(persona2.mostrar_saldo())

# Transferencia fallida (saldo insuficiente)
persona2.transferencia(4000, persona1)
print(persona1.mostrar_saldo())
print(persona2.mostrar_saldo())