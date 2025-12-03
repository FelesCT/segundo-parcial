import random

def eliminar_espacios_laterales(texto: str) -> str:
    """
    Elimina los espacios en blanco al inicio y al final de una cadena de texto.

    Esta función recorre manualmente el texto desde ambos extremos:
    - Avanza desde el inicio hasta encontrar el primer carácter no vacío.
    - Retrocede desde el final hasta encontrar el último carácter no vacío.
    - Devuelve la subcadena comprendida entre esos dos puntos.

    Parámetros:
        texto (str): Cadena de entrada que puede contener espacios al inicio y/o al final.

    Retorna:
        str: La misma cadena sin espacios laterales.
    """
    inicio = 0
    fin = len(texto)

    while inicio < fin and texto[inicio] == " ":
        inicio += 1

    while fin > inicio and texto[fin - 1] == " ":
        fin -= 1

    return texto[inicio:fin]

def eliminar_salto_linea(linea: str) -> str:
    """
    Elimina el carácter de salto de línea ('\n') de una cadena de texto.

    La función recorre cada carácter de la cadena y construye una nueva
    sin incluir los saltos de línea. Es útil para limpiar líneas leídas
    desde archivos de texto, donde cada línea suele terminar con '\n'.

    Parámetros:
        linea (str): Cadena de entrada que puede contener un salto de línea.

    Retorna:
        str: La misma cadena sin el carácter de salto de línea.
    """
    resultado = ""
    for caracter in linea:
        if caracter != "\n":
            resultado += caracter
    return resultado

def separar_por_pipes(linea: str) -> list:
    """
    Divide una cadena de texto en campos utilizando el carácter pipe ('|') como delimitador.

    La función recorre la línea carácter por carácter y construye una lista
    con cada campo separado. No utiliza métodos como split(), sino que
    implementa manualmente la lógica de separación para mayor control.

    Parámetros:
        linea (str): Cadena de entrada que contiene campos separados por '|'.

    Retorna:
        list: Lista de cadenas, cada una correspondiente a un campo separado.
    """
    partes = []
    campo = ""
    for caracter in linea:
        if caracter == "|":
            partes = partes + [campo]
            campo = ""
        else:
            campo += caracter
    partes = partes + [campo]
    return partes

def validar_numero_entero(texto:str) -> bool:

    """
    Verifica si una cadena de texto representa un número entero positivo.

    La función recorre cada carácter de la cadena y comprueba que todos
    sean dígitos entre '0' y '9'. Si encuentra algún carácter no válido
    o la cadena está vacía, retorna False. No utiliza métodos integrados
    como str.isdigit(), sino que implementa la validación manualmente.

    Parámetros:
        texto (str): Cadena de entrada que se desea validar.

    Retorna:
        bool: True si la cadena representa un número entero positivo,
              False en caso contrario.
    """
    if len(texto) == 0:
        return False

    for caracter in texto:
        if caracter < "0" or caracter > "9":
            return False

    return True

def leer_csv(ruta_archivo: str) -> list:
    """
    Lee un archivo de texto con formato CSV personalizado y construye una lista de preguntas.

    Cada línea del archivo debe contener cinco campos separados por el carácter pipe ('|'):
    1. El enunciado de la pregunta.
    2. La primera opción de respuesta.
    3. La segunda opción de respuesta.
    4. La tercera opción de respuesta.
    5. El índice (1, 2 o 3) que indica cuál de las opciones es la correcta.

    La función procesa cada línea de la siguiente manera:
    - Elimina el salto de línea al final.
    - Separa los campos usando el delimitador '|'.
    - Construye un diccionario con la pregunta, las opciones y la respuesta correcta.
    - Agrega el diccionario a la lista de preguntas.

    Parámetros:
        ruta_archivo (str): Ruta del archivo CSV personalizado que contiene las preguntas.

    Retorna:
        list: Lista de diccionarios, donde cada diccionario tiene la estructura:
            {
                "pregunta": str,
                "opciones": list[str],
                "respuesta_correcta": str
            }
    """
    lista = []

    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea_sin_salto = eliminar_salto_linea(linea)
            partes = separar_por_pipes(linea_sin_salto)

            if len(partes) == 5:
                pregunta = partes[0]
                opciones = [partes[1], partes[2], partes[3]]
                indice_correcta = partes[4]

                if indice_correcta == "1":
                    correcta = partes[1]
                elif indice_correcta == "2":
                    correcta = partes[2]
                elif indice_correcta == "3":
                    correcta = partes[3]
                else:
                    correcta = ""

                diccionario = {
                    "pregunta": pregunta,
                    "opciones": opciones,
                    "respuesta_correcta": correcta
                }

                lista = lista + [diccionario]

    return lista

def seleccionar_pregunta(lista_preguntas: list) -> dict:
    """Selecciona aleatoriamente una pregunta de una lista de preguntas.

    La función utiliza la librería `random` para generar un índice al azar
    dentro del rango de la lista recibida y retorna el diccionario que
    corresponde a esa posición. Cada elemento de la lista debe ser un
    diccionario con la estructura definida en `leer_csv`.

    Parámetros:
        lista_preguntas (list): Lista de preguntas, donde cada pregunta es
                                un diccionario con claves como 'pregunta',
                                'opciones' y 'respuesta_correcta'.

    Retorna:
        dict: Un diccionario que representa la pregunta seleccionada al azar."""
    indice = random.randint(0, len(lista_preguntas) - 1)
    return lista_preguntas[indice]

def mostrar_pregunta(pregunta: dict) -> None:
    """
    Imprime en consola una pregunta y sus tres opciones numeradas.

    Parámetros:
        pregunta (dict): Diccionario con 'pregunta' (str) y 'opciones' (list[str]).

    Retorna:
        None: Solo muestra texto en consola.
    """
    print("\n" + pregunta["pregunta"])
    print("1) " + pregunta["opciones"][0])
    print("2) " + pregunta["opciones"][1])
    print("3) " + pregunta["opciones"][2])

def evaluar_respuesta(pregunta: dict, respuesta_usuario: int) -> bool:
    """
    Verifica si la opción elegida por el usuario coincide con la respuesta correcta.

    Toma la opción seleccionada (1–3), la normaliza eliminando espacios laterales
    y la compara con la respuesta correcta de la pregunta.

    Parámetros:
        pregunta (dict): Diccionario con 'opciones' (list[str]) y 'respuesta_correcta' (str).
        respuesta_usuario (int): Índice de la opción elegida por el usuario (1, 2 o 3).

    Retorna:
        bool: True si la opción coincide con la respuesta correcta, False en caso contrario.
    """

    opcion_elegida = pregunta["opciones"][respuesta_usuario - 1]

    opcion_elegida = eliminar_espacios_laterales(opcion_elegida)
    respuesta_correcta = eliminar_espacios_laterales(pregunta["respuesta_correcta"])

    return opcion_elegida == respuesta_correcta

def validar_entrada_usuario() -> int:
    """
    Pide al usuario una respuesta (1, 2 o 3) y valida que sea correcta.

    Retorna:
        respuesta (int): Número elegido por el usuario (1, 2 o 3).
    """
    while True:
        entrada = input("Elige tu respuesta (1-3): ")

        if len(entrada) == 1:
            if entrada == "1" or entrada == "2" or entrada == "3":
                return int(entrada)
        
        print("Entrada inválida. Debes escribir 1, 2 o 3.")

def actualizar_estadisticas(resultado: bool, puntaje: int, aciertos: int, errores: int, vidas: int):
    """
    Actualiza puntaje, aciertos, errores y vidas según el resultado de la respuesta.

    Parámetros:
        resultado (bool): True si es correcta, False si es incorrecta.
        puntaje (int): Puntaje actual.
        aciertos (int): Cantidad de respuestas correctas.
        errores (int): Cantidad de respuestas incorrectas.
        vidas (int): Vidas restantes.

    Retorna:
        tupla: (puntaje, aciertos, errores, vidas) actualizados.
    """
    if resultado:
        puntaje += 1
        aciertos += 1
        print("Correcto")
    else:
        errores += 1
        vidas -= 1
        print("Incorrecto")
        print("Te quedan", vidas, "vidas")

    return puntaje, aciertos, errores, vidas

def mostrar_resultado_ronda(resultado: bool) -> None:
    """
    Imprime en consola si la respuesta fue correcta o incorrecta.

    Parámetros:
        resultado (bool): True si es correcta, False si es incorrecta.

    Retorna:
        None
    """
    if resultado:
        print("Correcto")
    else:
        print("Incorrecto")

def mostrar_estado(puntaje: int, aciertos: int, errores: int, vidas: int) -> None:
    """
    Muestra en consola el puntaje, aciertos, errores y vidas del jugador.

    Parámetros:
        puntaje (int): Puntaje actual.
        aciertos (int): Respuestas correctas.
        errores (int): Respuestas incorrectas.
        vidas (int): Vidas restantes.

    Retorna:
        None
    """
    print("Puntaje actual:", puntaje)
    print("Aciertos:", aciertos, "Errores:", errores)
    print("Vidas restantes:", vidas)
    print("-----------------------------")

def mostrar_resultados_finales(puntaje: int, aciertos: int, errores: int) -> None:
    """
    Muestra en consola los resultados finales del juego.

    Parámetros:
        puntaje (int): Puntaje acumulado.
        aciertos (int): Total de respuestas correctas.
        errores (int): Total de respuestas incorrectas.

    Retorna:
        None
    """
    print("Juego terminado")
    print("Puntaje final:", puntaje)
    print("Total aciertos:", aciertos)
    print("Total errores:", errores)

def jugar_ronda(lista_preguntas: list) -> bool:
    """
    Ejecuta una ronda del juego: selecciona una pregunta, la muestra,
    pide la respuesta del usuario, la evalúa y muestra el resultado.

    Parámetros:
        lista_preguntas (list): Lista de preguntas disponibles.

    Retorna:
        bool: True si la respuesta fue correcta, False si fue incorrecta.
    """

    pregunta = seleccionar_pregunta(lista_preguntas)

    mostrar_pregunta(pregunta)

    respuesta = validar_entrada_usuario()

    resultado = evaluar_respuesta(pregunta, respuesta)

    mostrar_resultado_ronda(resultado)

    return resultado

def jugar_varias_rondas(lista_preguntas: list, rondas: int) -> None:
    puntaje, aciertos, errores, vidas = 0, 0, 0, 3

    for i in range(rondas):
        if vidas == 0:
            print("Te quedaste sin vidas")
            break

        pregunta = seleccionar_pregunta(lista_preguntas)

        mostrar_pregunta(pregunta)

        respuesta = validar_entrada_usuario()

        resultado = evaluar_respuesta(pregunta, respuesta)

        puntaje, aciertos, errores, vidas = actualizar_estadisticas(
            resultado, puntaje, aciertos, errores, vidas
        )

        mostrar_estado(puntaje, aciertos, errores, vidas)

    mostrar_resultados_finales(puntaje, aciertos, errores)