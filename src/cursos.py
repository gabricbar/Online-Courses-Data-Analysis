from collections import Counter, defaultdict, namedtuple
import csv
from datetime import *
import matplotlib as mpl
from matplotlib import pyplot as plt

#<< >>


Curso = namedtuple("Curso", "institucion, fecha_salida, titulo_curso, asignaturas_curso,\
     certificado_de_honor, participantes, posts_foro, hombres, mujeres")

def lee_cursos(ruta_fichero):
    """
    Lee un fichero de datos csv con información sobre cursos online.

    Parámetros:
        - ruta_ficheros: la ruta del fichero CSV, del tipo str.

    Valor devolución:
        - Una lista de tuplas de tipo Curso, con la información del fichero.
    
    """
    with open(ruta_fichero, encoding="utf-8") as f:
        lector = csv.reader(f)
        next(lector)
        lista_cursos = []
        for institucion, fecha_salida, titulo_curso, asignaturas_curso, certificado_de_honor,\
             participantes, posts_foro, hombres, mujeres in lector:
            #Conversión de tipos
            fecha_salida=parsea_fecha(fecha_salida)
            asignaturas_curso=parsear_asignaturas(asignaturas_curso)
            certificado_de_honor= parsear_logico(certificado_de_honor)
            participantes= int(participantes)
            posts_foro= float(posts_foro)
            hombres= float(hombres)
            mujeres= float(mujeres)

            tupla = Curso(institucion, fecha_salida, titulo_curso, asignaturas_curso, certificado_de_honor,\
             participantes, posts_foro, hombres, mujeres)
            lista_cursos.append(tupla)
        return lista_cursos

def parsear_logico(int):
    """
    Recibe un entero que puede ser 1 o 0 y devuelve True en el primer caso y False en el segundo.
    Parámetros:
        - int: Un valor entero, que puede ser 1 o 0.

    Valor devolución:
        - Un valor booleano True o False, en función del valor recibido.
    
    """
    if int == "1":
        return True
    else:
        return False

def parsea_fecha(cadena):
    """
    Recibe una cadena con una fecha con el siguiente formato:
    mes/dia/año.
    Y devuelve un objeto datetime con la fecha indicada en la cadena
    Parámetros:
        - cadena: una cadena que representa una fecha

    Valor devolución:
        - Un tipo date ordenado tal que mes/dia/año.
    
    """
    return datetime.strptime(cadena, "%m/%d/%Y").date()

def parsear_asignaturas(cadena):
    """
    Recibe una cadena que contiene las distintas asignaturas que se
    imparten en ese curso y las separa como palabras distintas cada
    una de ellas, aprovechandose del separador que hay entre ellas (,).
    Parámetros:
        - cadena: Una cadena la cual queremos separar las distintas
        palabras que contiene.

    Valor devolución:
        - res: Una lista con las distintas palabras que contenian la 
        anterior cadena separadas como distintos valores.
    
    """
    res= cadena.split(", ")
    res[-1] = res[-1].replace("and ", "")
    return res

def filtra_por_institucion(registros, institucion):
    """
    Recibiendo los registros del dataset elige aquellos cuya institución sea la recibida
    y los muestra junto al titulo del curso.
    Parámetros:
        - registros: Lista de tuplas donde cada tupla es una fila del dataset.
        - institucion: String que puede ser MITx o HarvardX

    Valor devolución:
        - res: Una lista de tuplas con los titulos de curso y su institucion, de todos los cursos en los que la
        institución es Harvard.    
    """
    res=list()
    for r in registros:
        if r.institucion == institucion:
            res.append((r.institucion, r.titulo_curso))
    return res

def calcular_total_por_curso_certificado(registros):
    """
    Recibiendo los registros del dataset, dice el total de personas matriculadas en cursos con certificado.
    Parámetros:
        - registros: Lista de tuplas donde cada tupla es una fila del dataset.
    Valor devolución:
        - numerototalpersonas: el numero total de personas en cursos con certificado de honor.    
    """
    numerototalpersonas=0
    for r in registros:
        if r.certificado_de_honor == True:
            numerototalpersonas=numerototalpersonas+r.participantes
    return numerototalpersonas

def numero_maximo_participantes(registros, porcentaje, genero):
    """
    Recibiendo los registros del dataset, da la información del curso con el mayor número de participantes
    que tengan un porcentaje mayor a un número dado de un género dado.
    Parámetros:
        - registros: Lista de tuplas donde cada tupla es una fila del dataset.
        - porcentaje: Valor númerico tipo float.
        - genero: Valor str, puede ser H o M (Hombre o Mujer, respectivamente)
    Valor devolución:
        - res: lista de tuplas con una tupla con la informacion del curso que cumple las condiciones especificadas.    
    """
    lista=list()
    for r in registros:
        if genero=="H":
            if r.hombres >= porcentaje:
                lista.append(r)
        elif genero=="M":
            if r.mujeres >= porcentaje:
                lista.append(r)
    return max(lista, key=lambda r:r.participantes)

def mayor_cantidad_mujeres(registros, insti):
    """
    Recibiendo los registros del dataset, ordena los cursos según el porcentaje de mujeres que tengan tras
    filtrar por la institución elegida.
    Parámetros:
        - registros: Lista de tuplas donde cada tupla es una fila del dataset.
    Valor devolución:
        - res: lista de tuplas con todos los cursos ordenados según el porcentaje de mujeres que tengan.    
    """
    res=list()
    for r in registros:
        if r.institucion == insti:
            res.append(r)
            res.sort(reverse=True, key=lambda r:r.mujeres)
    return res

def diccionario_por_cursos(registros):
    """
    Recibiendo los registros del dataset, crea un diccionario cuyas claves son los años
    posibles de salida de los cursos.
    Parámetros:
        - registros: Lista de tuplas donde cada tupla es una fila del dataset.
    Valor devolución:
        - res: Diccionario que agrupa los cursos por sus años de salida.    
    """
    res= {}
    for r in registros:
        if r.fecha_salida.year not in res:
            res[r.fecha_salida.year]= [r]
        else:
            res[r.fecha_salida.year].append(r)
    return res

def cursos_por_asignaturas(registros):
    """
    Recibiendo los registros del dataset, elaborado un diccionario donde las claves son las asignaturas
    que hay en los cursos y el valor el número de cursos que tienen esa asignatura.
    Parámetros:
        - registros: Lista de tuplas donde cada tupla es una fila del dataset.
    Valor devolución:
        - res: Diccionario con las distintas asignaturas que hay en los cursos y el número de cursos que contienen
        cada una. 
    """
    res=list()
    for r in registros:
        for asignatura in r.asignaturas_curso:
            res.append(asignatura)
    return Counter(res)

def institucion_mas_participantes(registros):
    """
    Recibiendo los registros del dataset, elaborado un diccionario donde las claves son las instituciones
    y el valor el número de estudiantes que estudian en cursos de esa institución.
    Parámetros:
        - registros: Lista de tuplas donde cada tupla es una fila del dataset.
    Valor devolución:
        - max(res): Devuelve la clave del diccionario res con mayor valor, es decir,
        la institución con más participantes.
    """
    res=dict()
    for r in registros:
        if r.institucion not in res:
            res[r.institucion] = r.participantes
        else:
            res[r.institucion] += r.participantes
    return max(res)
    #He comprobado imprimiendo ambos resultados que se devolvía el correcto

def porcentaje_de_participantes_por_institucion(registros, institucion):
    """
    Recibiendo los registros del dataset, elabora un diccionario donde las claves son las instituciones
    y el valor el porcentaje de estudiantes respecto al total de estuciantes que estudian en cursos de esa institución.
    Parámetros:
        - registros: Lista de tuplas donde cada tupla es una fila del dataset.
    Valor devolución:
        - res: Diccionario que muestra el titulo de cada curso y el porcentaje de estudiantes que tiene, respecto
        al total de estudiantes de la institución dada.
    """
    participantesT=0
    for r in registros:
        if r.institucion == institucion:
            participantesT=participantesT+r.participantes
    res=defaultdict()
    for r in registros:
        if institucion == r.institucion:
            res[r.titulo_curso] =+ r.participantes/participantesT
    return res
    #añadiendo defaultdict en vez de dict ahora debería tener en cuenta cuando ya un titulo curso existe y añadirlo a ese

def n_cursos_con_más_foro_por_año(registros,n):
    """
    Recibiendo los registros del dataset, elabora un diccionario donde aparecen los n cursos de cada año con más actividad en el foro.
    Parámetros:
        - registros: Lista de tuplas donde cada tupla es una fila del dataset.
        - n: valor int dado
    Valor devolución:
        - res: Diccionario que empareja años de inicio de cursos con sus asignaturas y participación el foro y contine solo los n cursos con más actividad en el foro.
    """
    auxl=list()
    res=dict()
    for r in registros:
        if r.fecha_salida.year not in res:
            res[r.fecha_salida.year] = [r.posts_foro]
        else:
            res[r.fecha_salida.year].append(r.posts_foro)
    aux=dict()
    for clave,valor in res.items():
        res[clave]=sorted(valor, reverse=True)[:n]
    return res

def graficaparticipantesinstitucion(registros):
    """
    Recibiendo los registros del dataset, elabora un diccionario que asocia a cada institucion su numero de
    participantes y luego convierte la información a lista para poder crear una gráfica de barras con ella
    a la gráfica se le asigna el color rojo.
    Parámetros:
        - registros: Lista de tuplas donde cada tupla es una fila del dataset.
    Valor devolución:
        - plt.bar: Una grafica de barras con los datos de ambas instituciones.
    """
    res=dict()
    for r in registros:
        if r.institucion not in res:
            res[r.institucion] = r.participantes
        else:
            res[r.institucion] += r.participantes

    lista_inst=list()
    lista_participantes=list()
    for c,v in res.items():
        lista_inst.append(c)
        lista_participantes.append(v)
    plt.title("Cursos")
    plt.xlabel('Institución')
    plt.ylabel("Número de participantes\n(expresado en millones)")
    plt.bar(lista_inst, lista_participantes, color="red")
    plt.show()

def funcionsexo_institucion(registros):
    """
    Recibiendo los registros del dataset, elabora un 4 listas, los porcentajes de mujeres en MIT y en Harvard e
    idem pero con el porcentaje de hombres; luego ordena cada lista y la convierte en una función, se le asigna
    también un color, estilo y ancho distinto a cada función.
    Parámetros:
        - registros: Lista de tuplas donde cada tupla es una fila del dataset.
    Valor devolución:
        - plt.plot: Una función con los porcentajes de participantes (ordenados) de ambos géneros en cada institución.
    """
    listaMITm=list()
    listaHarm=list()
    listaMITh=list()
    listaHarh=list()
    for r in registros:
        if r.institucion == "MITx":
            listaMITm.append(r.mujeres)
            listaMITh.append(r.hombres)
        else:
            listaHarm.append(r.mujeres)
            listaHarh.append(r.hombres)
    LOMITm=sorted(listaMITm)
    LOMITh=sorted(listaMITh)
    LOHarm=sorted(listaHarm)
    LOHarh=sorted(listaHarh)

    plt.plot(LOMITh, label='Hombres MIT', color="green", linewidth=10, linestyle='-')
    plt.plot(LOHarh, label="Hombres Harvard",color="blue", linewidth=7, linestyle='-.')
    plt.plot(LOHarm, label='Mujeres Harvard', color="purple", linewidth=5, linestyle='--')
    plt.plot(LOMITm, label='Mujeres MIT', color="red", linewidth=2, linestyle=':')
    plt.ylabel('Número de participantes')
    plt.title("Cursos")
    plt.legend()
    plt.show()