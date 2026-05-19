# validar contraseña

# verifica si la contraseña esta vacia
def vacia(clave):

    if clave != "":
        return True
    else:
        return False

# verifica si la contraseña es lo suficientemente larga
def largo(clave):

    if len(clave) >= 8:
        return True
    else:
        return False

# verifica si la contraseña comienza con espacio
def espacio(clave):

    if clave[0] != " ":
        return True
    else:
        return False

# verifica si la contraseña contiene letras
def letras(clave):

    for i in range(len(clave)):

        if (clave[i] >= "a" and clave[i] <= "z") or (clave[i] >= "A" and clave[i] <= "Z"):
            return True
        
    return False

# verifica si algunos de los puntos anteriores se cumplio
def vali_contraseña(clave):

    if vacia(clave) == False:
        print("Error: la contraseña no puede estar vacía")
        return False

    elif largo(clave) == False:
        print("Error: debe tener al menos 8 caracteres")
        return False

    elif espacio(clave) == False:
        print("Error: no puede comenzar con espacios")
        return False

    elif letras(clave) == False:
        print("Error: debe contener al menos una letra")
        return False

    else:
        print ("contraseña aceptada")
        return True
    
# validar seguridad

def v_seguridad(clave):
    contiene_letra = False
    contiene_numero = False
    contiene_simbolo = False
    #simbolos que detectara
    simbolos = '!\"#$%&\'()*+,-./'

# recorre toda la contraseña
    for i in range(len(clave)):
        # verifica si la contraseña contiene letras
        if (clave[i] >= "a" and clave[i] <= "z") or (clave[i] >= "A" and clave[i] <= "Z"):
            
            contiene_letra = True
        # verifica si contiene numeros
        elif clave[i] >= "0" and clave[i] <= "9":

           contiene_numero = True

        else:
            #verifica si contiene simbolos
            for j in range(len(simbolos)):

                if clave[i] == simbolos[j]:
                    contiene_simbolo = True


    if len(clave) >= 8 and len(clave) <= 9 and contiene_letra == True and contiene_numero == False and contiene_simbolo == False:

        return "Nivel de su contraseña es debil"


    elif contiene_letra == True and contiene_numero == True and contiene_simbolo == False:

        return "Nivel de su contraseña es media"


    elif len(clave) >= 12 and contiene_letra == True and contiene_numero == True and  contiene_simbolo == True:

        return "Nivel de su contraseña es Alto"


    else:
        return "Nivel no definido"
    
