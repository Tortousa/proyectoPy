# Excepciones requeridas
class OpcionMenuInvalida(Exception):
    pass

class RespuestaInvalida(Exception):
    pass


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
    preguntas_facil = [
        {
            "enunciado": "¿Si en una carrera, adelantas al 2do, en que lugar quedarias?",
            "opciones": {
                "A": "1ero",
                "B": "2do",
                "C": "3ero",
                "D": "Ganador"
            },
            "correcta": "B"
        },
        {
            "enunciado": "¿Cual es el principal motivo por el cual la gente se divorcia?",
            "opciones": {
                "A": "Infidelidad",
                "B": "El matrimonio",
                "C": "Infertilidad",
                "D": "Trabajo"
            },
            "correcta": "B"
        },
        {
            "enunciado": "¿Cuál es el animal terrestre más rápido?",
            "opciones": {
                "A": "Guepardo",
                "B": "León",
                "C": "Pantera",
                "D": "Lince"
            },
            "correcta": "A"
        },
        {
            "enunciado": "¿Qué instrumento tiene teclas blancas y negras?",
            "opciones": {
                "A": "Guitarra",
                "B": "Piano",
                "C": "Violín",
                "D": "Saxofón"
            },
            "correcta": "B"
        },
        {
            "enunciado": "¿Cuál es el color resultado de mezclar azul y amarillo?",
            "opciones": {
                "A": "Verde",
                "B": "Naranja",
                "C": "Marrón",
                "D": "Morado"
            },
            "correcta": "A"
        }
    ]
    
    preguntas_media = [
        {
            "enunciado": "¿Cuál es la capital de Australia?",
            "opciones": {
                "A": "Sídney",
                "B": "Camberra",
                "C": "Melbourne",
                "D": "Perth"
            },
            "correcta": "B"
        },
        {
            "enunciado": "¿En qué año empezó la Segunda Guerra Mundial?",
            "opciones": {
                "A": "1939",
                "B": "1914",
                "C": "1945",
                "D": "1925"
            },
            "correcta": "A"
        },
        {
            "enunciado": "¿Qué gas constituye la mayor parte del aire?",
            "opciones": {
                "A": "Oxígeno",
                "B": "Nitrógeno",
                "C": "Hidrógeno",
                "D": "Dióxido de carbono"
            },
            "correcta": "B"
        },
        {
            "enunciado": "¿Cuál es el metal más ligero?",
            "opciones": {
                "A": "Litio",
                "B": "Aluminio",
                "C": "Magnesio",
                "D": "Cobre"
            },
            "correcta": "A"
        }
    ]
    
    preguntas_dificil = [
        {
            "enunciado": "¿Cuál es el único número real que es igual a su propio cubo?",
            "opciones": {
                "A": "0",
                "B": "1",
                "C": "-1",
                "D": "√2"
            },
            "correcta": "A"
        },
        {
            "enunciado": "¿Quién fue el primer científico en demostrar que la luz tiene naturaleza ondulatoria?",
            "opciones": {
                "A": "Newton",
                "B": "Young",
                "C": "Huygens",
                "D": "Fresnel"
            },
            "correcta": "B"
        },
        {
            "enunciado": "¿Qué filósofo escribió 'El ser y la nada'?",
            "opciones": {
                "A": "Heidegger",
                "B": "Sartre",
                "C": "Nietzsche",
                "D": "Kant"
            },
            "correcta": "B"
        },
        {
            "enunciado": "¿Cuál es el país con mayor número de volcanes activos en el mundo?",
            "opciones": {
                "A": "Indonesia",
                "B": "Japón",
                "C": "Chile",
                "D": "Islandia"
            },
            "correcta": "A"
        },
        {
            "enunciado": "¿Qué elemento químico tiene la mayor electronegatividad según la escala de Pauling?",
            "opciones": {
                "A": "Cloro",
                "B": "Oxígeno",
                "C": "Flúor",
                "D": "Nitrógeno"
            },
            "correcta": "C"
        }
    ]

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
