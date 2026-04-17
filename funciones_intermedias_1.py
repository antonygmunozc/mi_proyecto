
matriz = [ [10, 15, 20], [3, 7, 14] ]
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"}
]

ciudades = {
    "México": ["Ciudad de México", "Guadalajara", "Cancún"],
    "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}

coordenadas = [
    {"latitud": 8.2588997, "longitud": -84.9399704}
]

print("actualisacion de listas y diccionario")

matriz[1][0] = 6

cantantes[0].update({"nombre": "Enrique Martin Morales"})

mexico = ciudades["México"]
mexico[2] = "Monterrey"

coordenadas[0].update({"latitud": 9.9355431})

print(matriz)
print(cantantes)
print(ciudades)
print(coordenadas)


print("iterar lista de diccionario")
cantantes = [
    {"nombre": "Freddy mercury", "pais": "Inglaterra"},
    {"nombre": "Chayanne", "pais": "España"},
    {"nombre": "Michael Jackson", "pais": "Argentina"},
    {"nombre": "J Balvin", "pais": "República Dominicana"}
]

def iterarDiccionario(lista):
    for dic in lista:
        texto = ""
        for clave, valor in dic.items():
            texto += f"{clave} - {valor}, "
        print(texto.rstrip(", "))

iterarDiccionario(cantantes)


print(" obtener valores de una lista")
def iterarDiccionario2(llave, lista):
    for dic in lista:
        print(dic[llave])

iterarDiccionario2("nombre", cantantes)


print("iterar a traves de un diccionario")
España = {
    "ciudades": ["Madrid", "Barcelona", "Cataluña", "Valencia", "sevilla", "Murcia"],
    "comidas": ["pulpo a la gallega", "pan con jamon y tomate", "gazpacho", "Tortilla de papa", "Paella"]
}

def imprimirInformacion(diccionario):
    for clave, lista in diccionario.items():
        print(f"{len(lista)} {clave.upper()}")
        for elemento in lista:
            print(elemento)

imprimirInformacion(España)


print("Fin de la actividad")