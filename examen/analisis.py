#contar caracteres de contraseña
def contar_caracteres(caracter):

    letras = 0
    numeros = 0
    simbolos = 0
    espacios = 0
    #simbolos que detectara
    lista_simbolos = '!\"#$%&\'()*+,-./'

    #recorre los caracteres uno a uno
    for i in range(len(caracter)):

        if (caracter[i] >= "a" and caracter[i] <= "z") or (caracter[i] >= "A" and caracter[i] <= "Z"):

            letras += 1

        elif caracter[i] >= "0" and caracter[i] <= "9":

            numeros += 1

        elif caracter[i] == " ":

            espacios += 1

        else:

            for j in range(len(lista_simbolos)):

                if caracter[i] == lista_simbolos[j]:

                    simbolos += 1


    print(f"Cantidad de letras: {letras}")
    print(f"Cantidad de números: {numeros}")
    print(f"Cantidad de símbolos: {simbolos}")
    print(f"Cantidad de espacios: {espacios}")

#buscar caracter
def buscar_caracter(clave, caracter):

    contador = 0

    print("Posiciones encontradas:")

    for i in range(len(clave)):

        if clave[i] == caracter:

            contador += 1
            print(i)

    print(f"Cantidad de apariciones: {contador}")