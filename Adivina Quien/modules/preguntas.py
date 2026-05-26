def responder_pregunta(personaje, pregunta):

    if pregunta == "gafas":
        return personaje["gafas"]
    elif pregunta == "sombrero":
        return personaje["sombrero"]
    elif pregunta == "barba":
        return personaje["barba"]
    elif pregunta == "mujer":
        if personaje["genero"] == "femenino":
            return "si"
        else:
            return "no"
    elif pregunta == "hombre":
        if personaje["genero"] == "masculino":
            return "si"
        else:
            return "no"
    elif pregunta == "cabello negro":
        if personaje["cabello"] == "negro":
            return "si"
        else:
            return "no"
    elif pregunta == "cabello rubio":
        if personaje["cabello"] == "rubio":
            return "si"
        else:
            return "no"
    elif pregunta == "ojos cafes":
        if personaje["ojos"] == "cafe":
            return "si"
        else:
            return "no"

    return "Pregunta no válida"