import random
aminoacidos = {
    'A': 'alanina',
    'R': 'arginina',
    'N': 'asparagina',
    'D': 'acido aspartico',
    'C': 'cisteína',
    'E': 'acido glutamico',
    'Q': 'glutamina',
    'G': 'glicina',
    'H': 'histidina',
    'I': 'isoleucina',
    'L': 'leucina',
    'K': 'lisina',
    'M': 'metionina',
    'F': 'fenilalanina',
    'P': 'prolina',
    'S': 'serina',
    'T': 'treonina',
    'W': 'triptófano',
    'Y': 'tirosina',
    'V': 'valina'
}
unaletra = list(aminoacidos.keys())
def deconstruir_cadena():
    cadena = str(input("Ingrese una cadena de aminoácidos: ")).upper()
    letcadena = len(cadena)
    for i in range(letcadena):
        aa = cadena[i]
        if aa in aminoacidos.keys():
            print(aminoacidos.get(aa))
        else:
            print(f"Este caracter no pertenece al codigo de una letra de los aminoacidos: {aa}")
def deletrear_cadena():
    print("""A continuacion se nombran 10 aminoacidos.
    escribe la cadena (sin espacios, codigo de una letra) que forman""")
    cadena_formada = []
    for i in range(10):
        num = random.randint(0,19)
        aminoacido_random = unaletra[num]
        print (aminoacidos.get(aminoacido_random))
        cadena_formada.append(aminoacido_random) 
    cadena_usuario = (input("Ingrese la cadena que se forma: ").upper())
    incorrectas = 0
    for i in range(10):
        if cadena_formada[i] != cadena_usuario[i]:
            print(f"el aminoacido en la posicion {i + 1} ({aminoacidos.get(cadena_formada[i])}), es incorrecto")
            incorrectas += 1
        else:
            continue
    if incorrectas == 0:
        print("¡Lo hiciste muy bien!") 
    else:
        print(f"Tuviste {incorrectas} aminoacido(s) mal, sigue intentando")
        print(f"la respuesta correcta era: {cadena_formada}")
def lista_de_aa():
    for i in range(19):
        print(unaletra[i],":",aminoacidos.get(unaletra[i]))

while True:
    print("""
    -------------------------------------------
    elige que deseas realizar:
        1- ver lista de aminoacidos
        2- cadena a aminoacido 
        3- aminoacido a cadena
        4- finalizar
        (a continuacion escribe el número)""")
    eleccion = int(input())
    if eleccion == 1:
       lista_de_aa()
    elif eleccion == 2:
        deconstruir_cadena()
    elif eleccion == 3:
        deletrear_cadena()
    elif eleccion == 4:
        break
    else:
        print("Acción no existente")

