#reporte estadistico
def reporte(clave):
    #guarda cada variable
    letras = 0
    numeros = 0
    simbolos = 0
    repetidos = 0

    #simbolos que detectara
    lista_simbolos = '!\"#$%&\'()*+,-./'

    longitud = len(clave)


    for i in range(len(clave)):

        # verifica si la contraseña contiene letras
        if (clave[i] >= "a" and clave[i] <= "z") or (clave[i] >= "A" and clave[i] <= "Z"):

            letras += 1
        
        # verifica si contiene numeros
        elif clave[i] >= "0" and clave[i] <= "9":

            numeros += 1

        else:
            #verifica si contiene simbolos
            for j in range(len(lista_simbolos)):

                if clave[i] == lista_simbolos[j]:

                    simbolos += 1

        if i < len(clave) - 1:

            if clave[i] == clave[i + 1]:

                repetidos += 1

    #calcula los porcentajes
    porcentaje_letras = (letras * 100) / longitud
    porcentaje_numeros = (numeros * 100) / longitud
    porcentaje_simbolos = (simbolos * 100) / longitud


    print(f"Longitud total: {longitud}")
    print(f"Porcentaje de letras: {porcentaje_letras}%")
    print(f"Porcentaje de números: {porcentaje_numeros}%")
    print(f"Porcentaje de símbolos: {porcentaje_simbolos}%")
    print(f"Cantidad de caracteres repetidos consecutivamente: {repetidos}")