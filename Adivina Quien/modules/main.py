from cargar_datos import cargar_personajes
from personajes import seleccionar_personaje
from juego import iniciar_juego


personajes = cargar_personajes("data/personajes.txt")    

personaje_secreto = seleccionar_personaje(personajes)

iniciar_juego(personaje_secreto, personajes)
