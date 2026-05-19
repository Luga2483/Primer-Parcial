# funciones importadas
from validaciones import vali_contraseña, v_seguridad
from analisis import buscar_caracter, contar_caracteres
from extras import contraseña_invertida, es_palindromo, ordenar_contraseña
from reporte import reporte
opciones = 0
contraseña = ""
caracter = ""

while opciones != 9:
    # menu de opciones, detalla cada opcion a elegir
    print("----- MENÚ -----")
    print("1. Ingresar contraseña")
    print("2. Validar nivel de seguridad")
    print("3. Contar tipos de caracteres")
    print("4. Buscar caracter en especifico")
    print("5. Mostrar contraseña invertida")
    print("6. Generar reporte estadistico")
    print("7. Verificar si es palindromo")
    print("8. Ordenar caracteres de la contraseña")
    print("9. Salir")
    
    # variable que le pregunta al usuario que opcion colocar
    opciones = int(input("Elija una opcion: "))
    
    # while que permite reelegir una opcion al esta no coincidir
    while   opciones < 1 or opciones > 9:
        print ("opcion no valida")
        opciones = int(input("vuelva a elejir una opcion: "))

# if que permite que el comando se ejecute
    if opciones == 1:

        # while que permite reelegir la contraseña si esta no cumple los requisitos
        while True:
            contraseña = input("Ingrese una contraseña: ")
            
            if vali_contraseña (contraseña):
                print("Contraseña guardada correctamente")
                break
    elif opciones == 2:
        # detecta si la contraseña se coloco o esta vacia
        if contraseña == "":
         print("Primero debe ingresar una contraseña")

        else:
            print(v_seguridad (contraseña))

    elif opciones == 3:
        # detecta si la contraseña se coloco o esta
        if contraseña == "":
            print("Primero debe ingresar una contraseña")

        else:
            contar_caracteres (contraseña)
    elif opciones == 4:
        # detecta si la contraseña se coloco o esta
        if contraseña == "":
            print("Primero debe ingresar una contraseña")

        else:

            caracter = input("buscar: ")

            while len(caracter) != 1:
                caracter = input("Error, no se ingreso nada ")

        buscar_caracter(contraseña, caracter)
    elif opciones == 5:
        # detecta si la contraseña se coloco o esta
        if contraseña == "":
            print("Primero debe ingresar una contraseña")

        else:
            contraseña_invertida(contraseña)

    elif opciones == 6:
        # detecta si la contraseña se coloco o esta
        if contraseña == "":
            print("Primero debe ingresar una contraseña")

        else:
            reporte(contraseña)

    elif opciones == 7:
        # detecta si la contraseña se coloco o esta
        if contraseña == "":

            print("Primero debe ingresar una contraseña")

        else:

            es_palindromo(contraseña)

    elif opciones == 8:
        # detecta si la contraseña se coloco o esta
        if contraseña== "":

            print("Primero debe ingresar una contraseña")

        else:
            ordenar_contraseña(contraseña)
        
    else:
        opciones == 9
        
        print("Programa finalizado")