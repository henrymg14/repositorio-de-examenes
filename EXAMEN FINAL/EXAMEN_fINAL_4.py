from datetime import datetime


def decorador_tiempo(funcA):
    def funcionB(*args, **kwargs):
        # Obtener la hora actual
        ahora = datetime.now()
        hora = ahora.hour
        minuto = ahora.minute
        segundo = ahora.second

        # Mostrar mensaje de ejecución del decorador
        print("El decorador esta siendo ejecutado a las {} con {} minutos y {} segundos".format(hora,minuto,segundo))
        # Ejecutar la función decorada
        resultado = funcA(*args, **kwargs)

        return resultado

    return funcionB


@decorador_tiempo
def encontrar_mayor(**numeros):
    if not numeros:
        return None
    mayor = max(numeros.values())
    print("El mayor de {} es {}".format(numeros,mayor))
    return mayor

print("\nEjemplo 2:")
encontrar_mayor(value_1=15, value_2=3, value_3=28, value_4=13, value_5=7, value_6=19, value_7=10, value_8=22,
                value_9=45)
