#invertir contraseña
def contraseña_invertida(clave):
    #guarda la contraseña
    invertir = ""
    #cuenta los caracteres de la contraseña
    for i in range(len(clave) - 1, -1, -1):
        #escribe en la variante cada letra
        invertir += clave [i]

    print(f"Contraseña invertida: {invertir}")

#palindromo
def es_palindromo(clave):

    palindromo = True

    for i in range(len(clave) // 2):

        if clave[i] != clave[len(clave) - 1 - i]:

            palindromo = False


    if palindromo == True:

        print("La contraseña es un palíndromo")

    else:

        print("La contraseña no es un palíndromo")

#ordenar caracteres
def ordenar_contraseña(clave):

    opcion = int(input("Ingrese 1 para ascendente o 2 para descendente: "))

    while opcion != 1 and opcion != 2:

        print("Error.")
        opcion = int(input("Ingrese 1 para ascendente o 2 para descendente: "))

    caracteres = []

    for i in range(len(clave)):

        caracteres += [clave[i]]

    for i in range(len(caracteres) - 1):

        for j in range(len(caracteres) - 1 - i):


            if opcion == 1:

                if caracteres[j] > caracteres[j + 1]:

                    ordenada = caracteres[j]
                    caracteres[j] = caracteres[j + 1]
                    caracteres[j + 1] = ordenada


            
            elif opcion == 2:

                if caracteres[j] < caracteres[j + 1]:

                    ordenada = caracteres[j]
                    caracteres[j] = caracteres[j + 1]
                    caracteres[j + 1] = ordenada

    resultado = ""

    for i in range(len(caracteres)):

        resultado += caracteres[i]


    print(resultado)