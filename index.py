# Excepciones requeridas
class OpcionMenuInvalida(Exception):
    pass

class RespuestaInvalida(Exception):
    pass


# Funciones obligatorias según el enunciado
def mostrar_menu():
    print("1. Jugar")
    print("2. Instrucciones")
    print("3. Salir")


def leer_opcion_menu():
    opcion = input("Elige una opción (1-3): ")
    if opcion not in ("1", "2", "3"):
        raise OpcionMenuInvalida("Opción fuera de rango.")
    return int(opcion)


def mostrar_instrucciones():
    print("Hay 15 preguntas.")
    print("1-5: Fácil, 6-10: Media, 11-15: Difícil.")
    print("Responde A/B/C/D o P para plantarte.")
    print("Niveles seguros: 5 y 10.")
    print("Si fallas, caes al último nivel seguro.")


def crear_preguntas():
    preguntas_facil = []
    preguntas_media = []
    preguntas_dificil = []

    # Aquí irán tus 15 preguntas inventadas
    # Cada pregunta es un diccionario como:
    # {
    #   "enunciado": "...",
    #   "opciones": { "A":"...", "B":"...", "C":"...", "D":"..." },
    #   "correcta": "A"
    # }

    return preguntas_facil, preguntas_media, preguntas_dificil


def obtener_pregunta_por_numero(num, faciles, medias, dificiles):
    if 1 <= num <= 5:
        return faciles.pop(0)
    elif 6 <= num <= 10:
        return medias.pop(0)
    else:
        return dificiles.pop(0)


def mostrar_pregunta(num, premio_actual, premio_en_juego, pregunta):
    print(f"Pregunta {num}")
    print(f"Premio actual: {premio_actual}")
    print(f"Premio en juego: {premio_en_juego}")
    print(pregunta["enunciado"])
    for letra, texto in pregunta["opciones"].items():
        print(letra, "-", texto)


def leer_respuesta():
    r = input("Tu respuesta (A/B/C/D o P): ").upper()
    if r not in ("A", "B", "C", "D", "P"):
        raise RespuestaInvalida("Entrada no válida")
    return r


def jugar_partida():
    faciles, medias, dificiles = crear_preguntas()

    premios = [
        0, 100, 200, 300, 500, 1000,
        2000, 4000, 8000, 16000, 32000,
        64000, 125000, 250000, 500000, 1000000
    ]

    nivel_seguro = 0
    premio_actual = 0

    for numero in range(1, 16):
        pregunta = obtener_pregunta_por_numero(numero, faciles, medias, dificiles)
        premio_en_juego = premios[numero]
        mostrar_pregunta(numero, premio_actual, premio_en_juego, pregunta)

        try:
            resp = leer_respuesta()
        except RespuestaInvalida:
            print("Respuesta inválida. Intenta de nuevo.")
            continue

        if resp == "P":
            print("Te plantas con:", premio_actual)
            return

        if resp == pregunta["correcta"]:
            premio_actual = premio_en_juego
            if numero in (5, 10):
                nivel_seguro = premio_actual
            print("¡Correcto!")
        else:
            print("Fallaste. Te quedas con:", nivel_seguro)
            return

    print("¡HAS GANADO EL MILLÓN!")


def main():
    while True:
        mostrar_menu()
        try:
            opcion = leer_opcion_menu()
        except OpcionMenuInvalida:
            print("Opción incorrecta. Elige 1, 2 o 3.")
            continue

        if opcion == 1:
            jugar_partida()
        elif opcion == 2:
            mostrar_instrucciones()
        else:
            print("Saliendo del juego...")
            break


main()
