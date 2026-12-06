from cursos import *



################################################################
#  Funciones de test
################################################################

def test_lee_cursos(datos):
    """
    Muestra el número de elementos de datos, los 3 primeros registros y los 3 últimos registros.
    Parámetros:
        datos: lista de tuplas con información de cursos
    """

    print("\n===> Test de lee_cursos")
    print(f"\nLeidos {len(datos)} registros.")

    print("\nMostrando los primeros 3 registros:")
    print(datos[:3])

    print("\nMostrando los últimos 3 registros:")
    print(datos[-3:])
    print("#############################################################\n")

def test_filtra_por_institucion(datos):
    """
    Ejecuta la funcion filtra_por_institucion e indica cuantos registros cumplen el filtro
    Parámetros:
        datos: lista de tuplas con información de cursos
    """
    print("\n######################################################")
    print("\nTest de filtra_por_institucion:")
    institucion=input("Introduzca la institución de la que quiere recibir los registros (MITx o HarvardX): ")
    res=filtra_por_institucion(datos, institucion)
    print("\nNúmero de registros leídos:", len(res))
    print("\nMostrando los 5 primeros registros:\n")
    for i in range(0,5):
        print("--->",res[i])

def test_calcular_total_por_curso_certificado(datos):
    """
    Ejecuta la funcion calcular_total_por_curso
    Parámetros:
        datos: lista de tuplas con información de cursos
    """
    print("\n######################################################")
    print("\nTest calcular_total_por_curso_certificado:")
    print("\nEl número total de estudiantes en cursos certificados es de:", calcular_total_por_curso_certificado(datos), "\n")

def test_numero_maximo_participantes(datos):
    print("\n######################################################")
    print("\nTest número_máximo_participantes:")
    genero=input("Introduzca el género por el que quiere filtrar (H o M): ")
    porcentaje=float(input("Introduzca el porcentaje de participantes del sexo dado que quiere que supere el curso: "))
    print("\nEl curso con el mayor número de participantes tiene las siguientes características: \n\n",\
    numero_maximo_participantes(datos, porcentaje, genero))

def test_mayor_cantidad_mujeres(datos):
    print("\n######################################################")
    print("\nTest mayor_cantidad_mujeres:")
    insti=input("Introduzca la institución sobre la que quiere obtener la información (MITx o HarvardX): ")
    lista=mayor_cantidad_mujeres(datos, insti)
    print("\nLos cursos 3 cursos que mayor porcentaje de mujeres tienen son: ")
    for i in range(0,3):
        print("\nEl curso en la posición", i+1, "es--->", lista[i])
    print("\nLos cursos 3 cursos que menor porcentaje de mujeres tienen son: ")
    for i in range(0,3):
        print("\nEl curso en la posición", -1*(i+1), "es--->", lista[-(i+1)])

def test_diccionario_por_cursos(datos):
    print("\n######################################################")
    print("\nTest diccionario_por_cursos:")
    print("\nMostrando los 3 primeros cursos de cada año.")
    res=diccionario_por_cursos(datos)
    for año in [2012, 2013, 2014, 2015, 2016]:
        print("")
        for cursos in res[año][:3]:
            print(año,"--->", cursos, "\n")

def test_cursos_por_asignaturas(datos):
    print("\n######################################################")
    print("\nTest cursos_por_asignaturas:\n")
    dict=cursos_por_asignaturas(datos)
    for c,v in dict.items():
        print("La asignatura {} aparece en un total de {} cursos".format(c,v))

def test_institucion_mas_participantes(datos):
    print("\n######################################################")
    print("\nTest institucion_mas_participantes:")
    inst=institucion_mas_participantes(datos)
    print("\nLa institución que acumula más estudiantes es", inst)

def test_porcentaje_de_participantes_por_institucion(datos):
    print("\n######################################################")
    print("\nTest porcentaje_de_participantes_por_institucion:")
    #institucion=input("\nIntroduzca la institución sobre la que quiere obtener la información (MITx o HarvardX): ")
    dict=porcentaje_de_participantes_por_institucion(datos, institucion="MITx")
    print("Los resultados son mostrados respecto al total de participantes de la institución elegida,\
 por comodidad, se mostraran solo los 10 primeros:\n\n")
    i=0
    for c,v in dict.items():
        if i<10:
            print("{} ---- El curso de {} tiene del total de participantes el {}%".format(i+1,c,v))
            i=i+1

def test_n_cursos_con_más_foro_por_año(datos):
    print("\n######################################################")
    print("\nTest n_cursos_con_más_foro_por_año:")
    n=int(input("\nIntroduzca el número de datos que quiere ver: "))
    dict=n_cursos_con_más_foro_por_año(datos, n)
    print("\nSe mostraran a continuación los", n, "mayores valores de actividad en foro por años:\n")
    for c,v in list(dict.items()):
        print("En {} los mayores valores de actividad en el foro son: {}".format(c,v))

def test_graficaparticipantesinstitucion(datos):
    print(graficaparticipantesinstitucion(datos))

def test_funcionsexo_institucion(datos):
    print(funcionsexo_institucion(datos))


################################################################
#  Programa principal
################################################################
if __name__ == "__main__":
    datos = lee_cursos("data/courses_2(2).csv")

    #test_lee_cursos(datos)
    #test_filtra_por_institucion(datos)
    #test_calcular_total_por_curso_certificado(datos)
    #test_numero_maximo_participantes(datos)
    #test_mayor_cantidad_mujeres(datos)
    #test_diccionario_por_cursos(datos)
    #test_cursos_por_asignaturas(datos)
    #test_institucion_mas_participantes(datos)
    #test_porcentaje_de_participantes_por_institucion(datos)
    test_n_cursos_con_más_foro_por_año(datos)
    #test_graficaparticipantesinstitucion(datos)
    #test_funcionsexo_institucion(datos)