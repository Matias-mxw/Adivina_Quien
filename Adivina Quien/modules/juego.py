from preguntas import responder_pregunta

def mostrar_preguntas():
    print("\nPreguntas disponibles:")
    print("- gafas")
    print("- sombrero")
    print("- barba")
    print("- mujer")
    print("- hombre")
    print("- cabello negro")
    print("- cabello rubio")
    print("- ojos cafes")

def iniciar_juego(personaje_secreto, personajes):

    intentos = 3
    jugando = True
    print("=== ADIVINA QUIÉN ===")
    print("\nBienvenido a Adivina Quién. En este juego deberás descubrir el personaje secreto haciendo preguntas sobre sus características. "
        "Analiza bien las respuestas y trata de adivinar el personaje antes de quedarte sin intentos.\n")
    print("\nPersonajes disponibles:")
    
    for personaje in personajes:
        print("-", personaje["nombre"])

    while jugando:
        print("\n1. Hacer pregunta")
        print("2. Adivinar personaje")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":

            mostrar_preguntas()
            pregunta = input("Escribe tu pregunta: ").lower()
            respuesta = responder_pregunta(personaje_secreto,
                                           pregunta)
            
            print("Respuesta:", respuesta)

        elif opcion == "2":
            nombre = input("¿Quién es el personaje?: ")
            if nombre.lower() == personaje_secreto["nombre"].lower():
                print("¡Correcto! Ganaste.")

                jugando = False

            else:
                intentos -= 1
                print("Incorrecto.")
                print("Intentos restantes:", intentos)

                if intentos == 0:
                    print("Perdiste.")
                    print("El personaje era:",
                          personaje_secreto["nombre"])

                    jugando = False

        else:
            print("Opción inválida.")