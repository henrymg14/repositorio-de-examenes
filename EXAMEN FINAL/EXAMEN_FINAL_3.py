import datetime


def contar_parametros(funcA):
    def funcionB(*args, **kwargs):
        # Contar la cantidad de parámetros recibidos
        num_parametros = len(args) + len(kwargs)

        # Verificar si hay más de 1 parámetro
        if num_parametros <= 1:
            print("Error: La función debe recibir más de 1 parámetro.")
            return None

        print("La función recibió {}".format(num_parametros))

        # Ejecutar la función decorada
        resultado = funcA(*args, **kwargs)

        # Mensaje final
        print("La función fue ejecutada correctamente.")
        return resultado

    return funcionB


@contar_parametros
def registrar_alumno(nombre, edad, *notas, hora=None, minuto=None):
    # Obtener hora actual si no se proporciona
    ahora = datetime.datetime.now()
    hora = hora if hora is not None else ahora.hour
    minuto = minuto if minuto is not None else ahora.minute

    # Mostrar información del alumno
    print("El/La alumn@ {} de {} años ha sido registrado a las {} horas con {}".format(nombre, edad,hora,minuto))

    # Calcular promedio si hay notas
    if notas:
        promedio = sum(notas) / len(notas)
        print("Promedio de notas: {}".format(f'{promedio:.2f}'))

        return promedio
    return None



print("\n---  Registro correcto ---")
registrar_alumno("Pedro", 30, 11, 13, 14, 13, hora=16, minuto=20)

