from archivos import abrir_archivo

def cargar_personajes(nombre_archivo):

    archivo = abrir_archivo(nombre_archivo)
    personajes = []
    for linea in archivo:
        datos = linea.strip().split(",")
        personaje = {
            "nombre": datos[0],
            "genero": datos[1],
            "cabello": datos[2],
            "gafas": datos[3],
            "sombrero": datos[4],
            "barba": datos[5],
            "ojos": datos[6]
        }
        
        personajes.append(personaje)

    archivo.close()
    return personajes