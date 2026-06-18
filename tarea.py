def mostrar_menu():
    """"""
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Registrar reserva")
    print("2. Buscar reserva")
    print("3. Eliminar reserva")
    print("4. Actualizar confirmaciones")
    print("5. Mostrar reservas")
    print("6. Mostrar reservas confirmadas")  
    print("7. Salir")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opción (1-7): "))
            if 1 <= opcion <= 7:
                return opcion
            else:
                print("Error: La opción debe estar entre 1 y 7.")
        except ValueError:
            print("Error: Debe ingresar un número entero.")

def validar_cantidad_personas(valor):
    try:
        valor_int = int(valor)
        return 2 <= valor_int <= 20
    except ValueError:
        return False
    
    
def validar_nombre_solicitante(valor):
    try:
        valor = str(valor).strip()

        if not valor:
            return False
        
        if len(valor) < 5:
            return False
        
        for caracter in valor:
            if caracter.isdigit():
                return False
        
        for caracter in valor:
            if not caracter.isalpha() and not caracter.isspace():
                return False
        return True
    except:
        return False
    
def validar_tipo_sala(valor):
    try:
        valor = str(valor).strip().upper()
        
        if not valor:
            return False
        
        tipos_validos = {
            'P': 'P',
            'M': 'M', 
            'G': 'G',
            'PEQUEÑA': 'P',
            'MEDIANA': 'M',
            'GRANDE': 'G'
        }
        return valor in tipos_validos
    except:
        return False
    
def validar_horas_reserva(valor):
    try:
        valor_int = int(valor)
        return 1 <= valor_int <= 8
    except ValueError:
        return False    

def validar_codigo_reserva(codigo):
    try:
        codigo = str(codigo).strip()
        if not codigo:
            return False
        if len(codigo) != 7:
            return False
        if ' ' in codigo:
            return False
        if not codigo.upper().startswith('R'):
            return False
        return True
    except:
        return False

def validar_codigo_unico(reservas, codigo):
    try:
        codigo = str(codigo).strip()
        
        for reserva in reservas:
            if reserva['codigo_reserva'] == codigo:
                return False
        return True
    except:
        return False
    
def validar_datos_reserva(reservas, codigo, nombre, tipo_sala, cantidad, horas):
    resultados = {
        'codigo_formato': validar_codigo_reserva(codigo),
        'codigo_unico': validar_codigo_unico(reservas, codigo),
        'nombre': validar_nombre_solicitante(nombre),
        'tipo_sala': validar_tipo_sala(tipo_sala),
        'cantidad': validar_cantidad_personas(cantidad),
        'horas': validar_horas_reserva(horas),
        'todos_validos': False,
        'mensajes_error': []
    }
    
    if not resultados['codigo_formato']:
        resultados['mensajes_error'].append("Código inválido: Debe comenzar con 'R', tener 7 caracteres y no contener espacios.")
    
    if not resultados['codigo_unico']:
        resultados['mensajes_error'].append("El código de reserva ya existe. Debe ser único.")
    
    if not resultados['nombre']:
        resultados['mensajes_error'].append("Nombre inválido: Debe tener al menos 5 caracteres y no contener números.")
    
    if not resultados['tipo_sala']:
        resultados['mensajes_error'].append("Tipo de sala inválido: Debe ser 'P', 'M', 'G' o su nombre completo.")
    
    if not resultados['cantidad']:
        resultados['mensajes_error'].append("Cantidad inválida: Debe ser un número entre 2 y 20.")
    
    if not resultados['horas']:
        resultados['mensajes_error'].append("Horas inválidas: Debe ser un número entre 1 y 8.")
    
    # Verificar que todos sean válidos
    resultados['todos_validos'] = all([
        resultados['codigo_formato'],
        resultados['codigo_unico'],
        resultados['nombre'],
        resultados['tipo_sala'],
        resultados['cantidad'],
        resultados['horas']
    ])
    
    return resultados


def mostrar_errores_validacion(resultados):
    if resultados['todos_validos']:
        print("Todos los datos son válidos.")
        return
    
    print("\n Se encontraron los siguientes errores:")
    for i, error in enumerate(resultados['mensajes_error'], 1):
        print(f"{i}. {error}")

def agregar_reserva(reservas):

    print("\n--- Registrar nueva reserva ---")
    
    
    while True:
        codigo = input("Código de reserva (R + 6 dígitos, ej: R123456): ").strip()
        
        if not validar_codigo_reserva(codigo):
            print("Error: El código debe comenzar con 'R', tener exactamente 7 caracteres y no contener espacios.")
            continue
        
        if not validar_codigo_unico(reservas, codigo):
            print("Error: El código de reserva ya existe. Debe ser único.")
            continue
        
        break
    
    
    while True:
        nombre = input("Nombre del solicitante (mínimo 5 caracteres, sin números): ").strip()
        
        if not validar_nombre_solicitante(nombre):
            print("Error: El nombre debe tener al menos 5 caracteres y no contener números.")
            continue
        
        break
    
    
    while True:
        tipo_sala = input("Tipo de sala (P=Pequeña, M=Mediana, G=Grande): ").strip().upper()
        
        if not validar_tipo_sala(tipo_sala):
            print("Error: El tipo de sala debe ser 'P', 'M' o 'G'.")
            continue
        
        break


    while True:
        try:
            cantidad = int(input("Cantidad de personas (2-20): "))
            
            if not validar_cantidad_personas(cantidad):
                print("Error: La cantidad debe ser un número entero entre 2 y 20.")
                continue
            
            break
        except ValueError:
            print("Error: Debe ingresar un número entero.")
    
    while True:
        try:
            horas = int(input("Horas de reserva (1-8): "))
            
            if not validar_horas_reserva(horas):
                print("Error: Las horas deben ser un número entero entre 1 y 8.")
                continue
            
            break
        except ValueError:
            print("Error: Debe ingresar un número entero.")
    
    reserva = {
        'codigo_reserva': codigo,
        'nombre_solicitante': nombre,
        'tipo_sala': tipo_sala,
        'cantidad_personas': cantidad,
        'horas_reserva': horas,
        'confirmada': False
    }
    
    reservas.append(reserva)
    print("¡Reserva registrada exitosamente!")
    return True

def buscar_reserva(reservas, codigo_reserva):
    codigo_reserva = str(codigo_reserva).strip()
    
    for i, reserva in enumerate(reservas):
        if reserva['codigo_reserva'] == codigo_reserva:
            return i
    
    return -1

def eliminar_reserva(reservas, codigo_reserva):
    posicion = buscar_reserva(reservas, codigo_reserva)
    
    if posicion != -1:
        reserva_eliminada = reservas.pop(posicion)
        print(f"Reserva '{reserva_eliminada['codigo_reserva']}' eliminada correctamente.")
        return True
    else:
        print(f"No se encontró ninguna reserva con el código '{codigo_reserva}'.")
        return False
    
def actualizar_confirmaciones(reservas):
    if not reservas:
        print("No hay reservas para actualizar.")
        return
    
    contador_actualizadas = 0
    
    for reserva in reservas:
        if reserva['cantidad_personas'] >= 10:
            if not reserva['confirmada']:
                contador_actualizadas += 1
            reserva['confirmada'] = True
        else:
            if reserva['confirmada']:
                contador_actualizadas += 1
            reserva['confirmada'] = False
    
    print(f"Se actualizaron {contador_actualizadas} reservas.")
    print("Confirmaciones actualizadas correctamente.")

def mostrar_reservas(reservas):
    if not reservas:
        print("No hay reservas registradas.")
        return
    
    print("\n=== LISTA DE RESERVAS ===")
    
    for i, reserva in enumerate(reservas, 1):
        print(f"Reserva #{i}")
        print(f"  Código: {reserva['codigo_reserva']}")
        print(f"  Solicitante: {reserva['nombre_solicitante']}")
        
        tipo_nombre = {'P': 'Pequeña', 'M': 'Mediana', 'G': 'Grande'}
        print(f"  Tipo de sala: {tipo_nombre[reserva['tipo_sala']]} ({reserva['tipo_sala']})")
        
        print(f"  Cantidad de personas: {reserva['cantidad_personas']}")
        print(f"  Horas de reserva: {reserva['horas_reserva']}")
        print(f"  Confirmada: {'Sí' if reserva['confirmada'] else 'No'}")

def mostrar_reservas_confirmadas(reservas):
    reservas_confirmadas = []
    
    for reserva in reservas:
        if reserva['confirmada']:
            reservas_confirmadas.append(reserva)
    
    if not reservas_confirmadas:
        print("No hay reservas confirmadas.")
        return
    
    print("\n=== RESERVAS CONFIRMADAS ===")
    print("-" * 80)
    
    for i, reserva in enumerate(reservas_confirmadas, 1):
        print(f"Reserva confirmada #{i}")
        print(f"Código: {reserva['codigo_reserva']}")
        print(f"Solicitante: {reserva['nombre_solicitante']}")
        
        tipo_nombre = {'P': 'Pequeña', 'M': 'Mediana', 'G': 'Grande'}
        print(f"Tipo de sala: {tipo_nombre[reserva['tipo_sala']]} ({reserva['tipo_sala']})")
        
        print(f"Cantidad de personas: {reserva['cantidad_personas']}")
        print(f"Horas de reserva: {reserva['horas_reserva']}")

def opcion_buscar_reserva(reservas):
    codigo = input("Ingrese el código de reserva a buscar: ").strip()
    posicion = buscar_reserva(reservas, codigo)
    
    if posicion != -1:
        print(f"Reserva encontrada en la posición {posicion + 1} (índice {posicion}).")
        
        reserva = reservas[posicion]
        print("Detalles de la reserva:")
        print(f"  Solicitante: {reserva['nombre_solicitante']}")
        
        tipo_nombre = {'P': 'Pequeña', 'M': 'Mediana', 'G': 'Grande'}
        print(f"  Tipo de sala: {tipo_nombre[reserva['tipo_sala']]} ({reserva['tipo_sala']})")
        
        print(f"  Cantidad de personas: {reserva['cantidad_personas']}")
        print(f"  Horas de reserva: {reserva['horas_reserva']}")
        print(f"  Confirmada: {'Sí' if reserva['confirmada'] else 'No'}")
    else:
        print(f"No se encontró ninguna reserva con el código '{codigo}'.")

def opcion_eliminar_reserva(reservas):

    codigo = input("Ingrese el código de reserva a eliminar: ").strip()
    eliminar_reserva(reservas, codigo)

def main():
    reservas = []
    
    print("¡Bienvenido al Sistema de Gestión de Reservas de Salas!")
    
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        
        if opcion == 1:
            agregar_reserva(reservas)
        
        elif opcion == 2:
            if not reservas:
                print("No hay reservas registradas para buscar.")
            else:
                opcion_buscar_reserva(reservas)
        
        elif opcion == 3:
            if not reservas:
                print("No hay reservas registradas para eliminar.")
            else:
                opcion_eliminar_reserva(reservas)
        
        elif opcion == 4:
            actualizar_confirmaciones(reservas)
        
        elif opcion == 5:
            mostrar_reservas(reservas)
        
        elif opcion == 6:
            mostrar_reservas_confirmadas(reservas)
        
        elif opcion == 7:
            print("¡Gracias por usar el sistema! ¡Hasta luego!")
            break

if __name__ == "__main__":
    main()        