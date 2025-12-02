import random

# ===== COLORES =====
RESET = "\033[0m"
ROJO = "\033[91m"
VERDE = "\033[92m"
AMARILLO = "\033[93m"
AZUL = "\033[94m"
MAGENTA = "\033[95m"
CIAN = "\033[96m"
BLANCO = "\033[97m"
NEGRITA = "\033[1m"

# ===== BANNERS =====
def mostrar_banner_inicial():
    print(MAGENTA + NEGRITA + """
██╗   ██╗██╗   ██╗██╗██╗     ██╗ ██████╗ ███████╗███████╗
██║   ██║██║   ██║██║██║     ██║██╔════╝ ██╔════╝██╔════╝
██║   ██║██║   ██║██║██║     ██║██║  ███╗█████╗  ███████╗
╚██╗ ██╔╝██║   ██║██║██║     ██║██║   ██║██╔══╝  ╚════██║
 ╚████╔╝ ╚██████╔╝██║███████╗██║╚██████╔╝███████╗███████║
  ╚═══╝   ╚═════╝ ╚═╝╚══════╝╚═╝ ╚═════╝ ╚══════╝╚══════╝

           """ + RESET)
    print(CIAN + "       ¡Bienvenido a QUIÉN QUIERE SER MILLONARIO!" + RESET)
    print(AZUL + "────────────────────────────────────────────────────────\n" + RESET)

def mostrar_banner_game_over():
    print(ROJO + NEGRITA + """
    
     ██████╗  █████╗  ███╗   ███╗ ███████╗      ██████╗ ██╗   ██╗███████╗██████╗ 
    ██╔════╝ ██╔══██╗ ████╗ ████║ ██╔════╝     ██╔═══██╗██║   ██║██╔════╝██╔══██╗
    ██║  ███╗███████║ ██╔████╔██║ █████╗       ██║   ██║██║   ██║█████╗  ██████╔╝
    ██║   ██║██╔══██║ ██║╚██╔╝██║ ██╔══╝       ██║   ██║╚██╗ ██╔╝██╔══╝  ██╔══██╗
    ╚██████╔╝██║  ██║ ██║ ╚═╝ ██║ ███████╗     ╚██████╔╝ ╚████╔╝ ███████╗██║  ██║
     ╚═════╝ ╚═╝  ╚═╝ ╚═╝     ╚═╝ ╚══════╝      ╚═════╝   ╚═══╝  ╚══════╝╚═╝  ╚═╝
    
    """ + RESET)

def mostrar_banner_win():
    print(VERDE + NEGRITA + """
    
    ██╗    ██╗██╗███╗   ██╗
    ██║    ██║██║████╗  ██║
    ██║ █╗ ██║██║██╔██╗ ██║
    ██║███╗██║██║██║╚██╗██║
    ╚███╔███╔╝██║██║ ╚████║
     ╚══╝╚══╝ ╚═╝╚═╝  ╚═══╝
    
    """ + RESET)
    print(CIAN + NEGRITA + "¡VICTORIA! HAS GANADO UN MILLÓN DE EUROS." + RESET)

# ===== EXCEPCIONES =====
class OpcionMenuInvalida(Exception):
    pass

class RespuestaInvalida(Exception):
    pass

# ===== MENÚ =====
def mostrar_menu():
    print(AMARILLO + NEGRITA + "\n=== MENÚ PRINCIPAL ===" + RESET)
    print("1. " + VERDE + "Jugar" + RESET)
    print("2. " + AZUL + "Instrucciones" + RESET)
    print("3. " + ROJO + "Salir\n" + RESET)

def leer_opcion_menu():
    opcion = input("Elige una opción (1-3): ")
    if opcion not in ("1", "2", "3"):
        raise OpcionMenuInvalida()
    return int(opcion)

# ===== INSTRUCCIONES =====
def mostrar_instrucciones():
    print(AZUL + NEGRITA + "\n=== INSTRUCCIONES ===" + RESET)
    print(AMARILLO + "• 15 preguntas totales" + RESET)
    print("• Preguntas fáciles: 1-5")
    print("• Preguntas medias: 6-10")
    print("• Preguntas difíciles: 11-15")
    print(MAGENTA + "• Responde con A/B/C/D" + RESET)
    print(VERDE + "• Puedes plantarte antes de cada pregunta (excepto la primera)" + RESET)
    print("• Niveles seguros (se guarda el dinero al acertar): 5 y 10\n" + RESET)

# ===== CONFIRMAR PLANTARSE =====
def confirmar_plantarse(premio_actual):
    print(AMARILLO + "\n--- DECISIÓN IMPORTANTE ---" + RESET)
    print(VERDE + f"Dinero asegurado (al acertar la anterior): {premio_actual}€" + RESET)
    
    opcion = input(BLANCO + "Pulsa [P] para PLANTARTE ahora y llevarte tu premio, o [ENTER] para seguir jugando: " + RESET).strip().upper()
    
    if opcion == "P":
        return True
    return False

# ===== PREGUNTAS =====
def crear_preguntas():
    preguntas_facil = [
        {
            "enunciado": "¿Bajo el reinado de qué Reyes se completó la Reconquista y se produjo el Descubrimiento de América en 1492?",
            "opciones": {
                "A": "Carlos V y Isabel",
                "B": "Felipe II y Juana",
                "C": "Reyes Católicos (Fernando e Isabel)",
                "D": "Felipe V y María"
            },
            "correcta": "C"
        },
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
            "enunciado": "¿Qué personaje de Disney es conocido por llevar un arco y flechas, y ser la princesa de Escocia?",
            "opciones": {
                "A": "Rapunzel",
                "B": "Bella",
                "C": "Mérida",
                "D": "Mulán"
            },
            "correcta": "C"
        },
        {
            "enunciado": "¿Cual es la principal causa de divorcio en el mundo?",
            "opciones": {
                "A": "Infidelidad",
                "B": "Falta de compromiso",
                "C": "Infertilidad",
                "D": "Problemas económicos"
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
            "enunciado": "¿Cuál fue el primer virreinato establecido por la Corona en América, con capital en Ciudad de México?",
            "opciones": {
                "A": "Virreinato del Perú",
                "B": "Virreinato de Nueva España",
                "C": "Virreinato de Nueva Granada",
                "D": "Capitanía General de Chile"
            },
            "correcta": "B"
        },
        {
            "enunciado": "¿Qué territorio de Asia fue la base comercial española, conectada con el Virreinato de Nueva España a través del Galeón de Manila?",
            "opciones": {
                "A": "Taiwán",
                "B": "Malaca",
                "C": "Filipinas",
                "D": "Indonesia"
            },
            "correcta": "C"
        },
        {
            "enunciado": "¿Cuál es el nombre del hueso más largo del cuerpo humano?",
            "opciones": {
                "A": "Radio",
                "B": "Tibia",
                "C": "Peroné",
                "D": "Fémur"
            },
            "correcta": "D"
        },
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
            "enunciado": "¿Qué monarca español, conocido como el Rey Solitario o el Prudente, gobernó en el apogeo del imperio, controlando territorios en los cinco continentes?",
            "opciones": {
                "A": "Carlos I",
                "B": "Fernando II",
                "C": "Felipe II",
                "D": "Carlos III"
            },
            "correcta": "C"
        },
        {
            "enunciado": "¿Qué virreinato del Imperio Español fue conocido como la 'Joyas de la Corona' y centro cultural, llegando a tener la Real y Pontificia Universidad de México, la primera de América del Norte?",
            "opciones": {
                "A": "Virreinato del Perú",
                "B": "Virreinato de Nueva Granada",
                "C": "Virreinato del Río de la Plata",
                "D": "Virreinato de Nueva España"
            },
            "correcta": "D"
        },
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
    
    random.shuffle(preguntas_facil)
    random.shuffle(preguntas_media)
    random.shuffle(preguntas_dificil)

    return preguntas_facil, preguntas_media, preguntas_dificil

# ===== SELECCIÓN DE PREGUNTA =====
def obtener_pregunta_por_numero(num, faciles, medias, dificiles):
    if 1 <= num <= 5:
        return faciles.pop(0)
    elif 6 <= num <= 10:
        return medias.pop(0)
    else:
        return dificiles.pop(0)

# ===== MOSTRAR PREGUNTA =====
def mostrar_pregunta(num, premio_actual, premio_en_juego, pregunta):
    print(AZUL + f"\n────────── PREGUNTA {num} ──────────" + RESET)
    print(VERDE + f"Premio actual: {premio_actual}€" + RESET)
    print(AMARILLO + f"Premio si aciertas: {premio_en_juego}€\n" + RESET)

    print(MAGENTA + NEGRITA + pregunta["enunciado"] + RESET)
    print()

    for letra, texto in pregunta["opciones"].items():
        print(CIAN + letra + RESET, "-", BLANCO + texto + RESET)

# ===== LEER RESPUESTA =====
def leer_respuesta():
    r = input("\nTu respuesta (A/B/C/D): ").strip().upper()
    if r not in ("A", "B", "C", "D"):
        raise RespuestaInvalida()
    return r

# ===== JUGAR =====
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
        if numero > 1:
            if confirmar_plantarse(premio_actual):
                print(AMARILLO + f"\n¡Decides plantarte! Te llevas {premio_actual}€." + RESET)
                return

        pregunta = obtener_pregunta_por_numero(numero, faciles, medias, dificiles)
        premio_en_juego = premios[numero]
        mostrar_pregunta(numero, premio_actual, premio_en_juego, pregunta)

        while True:
            try:
                resp = leer_respuesta()
                break
            except RespuestaInvalida:
                print(ROJO + "Respuesta inválida. Intenta de nuevo. (Solo A/B/C/D)" + RESET)

        if resp == pregunta["correcta"]:
            print(VERDE + NEGRITA + "¡Correcto!" + RESET)
            premio_actual = premio_en_juego
            if numero in (5, 10):
                nivel_seguro = premio_actual
                print(CIAN + "¡Nivel seguro alcanzado!" + RESET)
        else:
            mostrar_banner_game_over()
            print(AMARILLO + f"La respuesta correcta era {pregunta['correcta']}." + RESET)
            print(AMARILLO + f"Te quedas con el premio seguro de {nivel_seguro}€." + RESET)
            return

    mostrar_banner_win()


# ===== MAIN =====
def main():
    mostrar_banner_inicial()
    while True:
        mostrar_menu()
        try:
            opcion = leer_opcion_menu()
        except OpcionMenuInvalida:
            print(ROJO + "Opción incorrecta. Debe ser 1, 2 o 3." + RESET)
            continue

        if opcion == 1:
            jugar_partida()
        elif opcion == 2:
            mostrar_instrucciones()
        else:
            print(ROJO + "Saliendo del juego..." + RESET)
            break

main()
