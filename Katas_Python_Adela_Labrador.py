
# ============================================================================
# KATAS DE PYTHON - ADELA LABRADOR
# Fecha: Diciembre 2026
# Descripción: Resolución de los ejercicios de lógica en Python
# ============================================================================


# ===================== KATA 1 =====================

# Ejercicio 1: Frecuencia de letras en un texto
def frecuencia_letras(texto):
    frecuencias = {}
    for letra in texto:
        if letra != ' ':
            if letra in frecuencias:
                frecuencias[letra] += 1
            else:
                frecuencias[letra] = 1
    return frecuencias


# Ejercicio 2: Doble de cada valor con map()
def doble_valores(lista):
    return list(map(lambda x: x * 2, lista))


# Ejercicio 3: Palabras que contienen un objetivo
def buscar_palabra(lista_palabras, objetivo):
    resultado = []
    for palabra in lista_palabras:
        if objetivo in palabra:
            resultado.append(palabra)
    return resultado


# Ejercicio 4: Diferencia entre dos listas con map()
def diferencia_listas(lista1, lista2):
    return list(map(lambda x, y: x - y, lista1, lista2))


# Ejercicio 5: Media y estado (aprobado/suspenso)
def calcular_estado(notas, nota_aprobado=5):
    media = sum(notas) / len(notas)
    if media >= nota_aprobado:
        estado = "aprobado"
    else:
        estado = "suspenso"
    return (media, estado)


# Ejercicio 6: Factorial recursivo
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)


# Ejercicio 7: Lista de tuplas a strings con map()
def tuplas_a_strings(lista_tuplas):
    return list(map(str, lista_tuplas))


# Ejercicio 8: División con manejo de excepciones
def dividir_numeros():
    try:
        num1 = float(input("Primer número: "))
        num2 = float(input("Segundo número: "))
        resultado = num1 / num2
        print(f"División exitosa: {resultado}")
    except ValueError:
        print("Error: Debes introducir un valor numérico.")
    except ZeroDivisionError:
        print("Error: No se puede dividir por cero.")


# Ejercicio 9: Filtrar mascotas prohibidas con filter()
def filtrar_mascotas(lista_mascotas):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    return list(filter(lambda x: x not in prohibidas, lista_mascotas))


# Ejercicio 10: Promedio con excepción personalizada
class ListaVaciaError(Exception):
    pass

def promedio(lista):
    if len(lista) == 0:
        raise ListaVaciaError("La lista no puede estar vacía")
    return sum(lista) / len(lista)


# Ejercicio 11: Pedir edad con validación
def pedir_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            raise ValueError("La edad debe estar entre 0 y 120 años")
        print(f"Edad registrada: {edad}")
    except ValueError as e:
        print(f"Error: {e}")


# Ejercicio 12: Longitud de cada palabra con map()
def longitud_palabras(frase):
    return list(map(len, frase.split()))


# Ejercicio 13: Mayúsculas y minúsculas sin repetir con map()
def mayus_minus(caracteres):
    return list(map(lambda c: (c.upper(), c.lower()), set(caracteres)))


# Ejercicio 14: Palabras que empiezan por una letra con filter()
def empieza_por(lista, letra):
    return list(filter(lambda p: p.startswith(letra), lista))


# Ejercicio 15: Lambda que suma 3
suma_3 = lambda x: x + 3


# Ejercicio 16: Palabras más largas que n con filter()
def palabras_largas(lista, n):
    return list(filter(lambda p: len(p) > n, lista))


# Ejercicio 17: Lista de dígitos a número con reduce()
from functools import reduce

def digitos_a_numero(lista):
    return reduce(lambda x, y: x * 10 + y, lista)


# Ejercicio 18: Filtrar estudiantes con calificación >= 90
def mejores_estudiantes(estudiantes):
    return list(filter(lambda e: e['calificacion'] >= 90, estudiantes))


# Ejercicio 19: Lambda que filtra impares
filtrar_impares = lambda lista: list(filter(lambda x: x % 2 != 0, lista))


# Ejercicio 20: Obtener solo valores int con filter()
def solo_enteros(lista):
    return list(filter(lambda x: type(x) == int, lista))


# Ejercicio 21: Lambda que calcula el cubo
cubo = lambda x: x ** 3


# Ejercicio 22: Producto total con reduce()
def producto_total(lista):
    return reduce(lambda x, y: x * y, lista)


# Ejercicio 23: Concatenar palabras con reduce()
def concatenar_palabras(lista):
    return reduce(lambda x, y: x + " " + y, lista)


# Ejercicio 24: Diferencia total con reduce()
def diferencia_total(lista):
    return reduce(lambda x, y: x - y, lista)


# Ejercicio 25: Contar caracteres en una cadena
def contar_caracteres(texto):
    return len(texto)


# ===================== KATA 2 =====================

# Ejercicio 26: Lambda que calcula el resto
resto = lambda a, b: a % b


# Ejercicio 27: Promedio de una lista
def promedio_lista(lista):
    return sum(lista) / len(lista)


# Ejercicio 28: Primer elemento duplicado
def primer_duplicado(lista):
    vistos = set()
    for elem in lista:
        if elem in vistos:
            return elem
        vistos.add(elem)
    return None


# Ejercicio 29: Enmascarar variable excepto últimos 4
def enmascarar(variable):
    texto = str(variable)
    if len(texto) <= 4:
        return texto
    return '#' * (len(texto) - 4) + texto[-4:]


# Ejercicio 30: Determinar si son anagramas
def son_anagramas(p1, p2):
    return sorted(p1) == sorted(p2)


# Ejercicio 31: Buscar nombre en lista (con excepción)
def buscar_nombre():
    nombres = input("Ingresa nombres separados por coma: ").split(',')
    buscar = input("Nombre a buscar: ")
    if buscar in nombres:
        print("Nombre encontrado")
    else:
        raise Exception("El nombre no está en la lista")


# Ejercicio 32: Buscar puesto de empleado
def buscar_puesto(nombre, empleados):
    for emp in empleados:
        if emp['nombre'] == nombre:
            return emp['puesto']
    return "La persona no trabaja aquí"


# Ejercicio 33: Lambda que suma elementos de dos listas
sumar_listas = lambda l1, l2: list(map(lambda x, y: x + y, l1, l2))


# Ejercicio 34: Clase Arbol
class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [r + 1 for r in self.ramas]

    def quitar_rama(self, posicion):
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)

    def info_arbol(self):
        return f"Tronco: {self.tronco}, Ramas: {len(self.ramas)}, Longitudes: {self.ramas}"


# Ejercicio 35: Clase UsuarioBanco
class UsuarioBanco:
    def __init__(self, nombre, saldo, tiene_cuenta):
        self.nombre = nombre
        self.saldo = saldo
        self.tiene_cuenta = tiene_cuenta

    def retirar_dinero(self, cantidad):
        if self.saldo >= cantidad:
            self.saldo -= cantidad
        else:
            raise ValueError("Saldo insuficiente")

    def transferir_dinero(self, otro_usuario, cantidad):
        if self.saldo >= cantidad:
            self.saldo -= cantidad
            otro_usuario.saldo += cantidad
        else:
            raise ValueError("Saldo insuficiente para transferir")

    def agregar_dinero(self, cantidad):
        self.saldo += cantidad


# ===================== KATA 3 =====================

# Ejercicio 37: Función procesar_texto
def contar_palabras(texto):
    palabras = texto.split()
    conteo = {}
    for p in palabras:
        conteo[p] = conteo.get(p, 0) + 1
    return conteo

def reemplazar_palabras(texto, original, nueva):
    return texto.replace(original, nueva)

def eliminar_palabra(texto, palabra):
    return texto.replace(palabra, "")

def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar" and len(args) == 2:
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar" and len(args) == 1:
        return eliminar_palabra(texto, args[0])
    else:
        return "Opción no válida o argumentos incorrectos"


# Ejercicio 38: Momento del día
def momento_del_dia(hora):
    if 6 <= hora < 12:
        return "de día"
    elif 12 <= hora < 20:
        return "de tarde"
    else:
        return "de noche"


# Ejercicio 39: Calificación en texto
def calificacion_texto(nota):
    if nota < 70:
        return "insuficiente"
    elif nota < 80:
        return "bien"
    elif nota < 90:
        return "muy bien"
    else:
        return "excelente"


# Ejercicio 40: Calcular área de figura
import math

def calcular_area(figura, datos):
    if figura == "rectangulo":
        return datos[0] * datos[1]
    elif figura == "circulo":
        return math.pi * (datos[0] ** 2)
    elif figura == "triangulo":
        return (datos[0] * datos[1]) / 2
    else:
        return "Figura no reconocida"


# Ejercicio 41: Monto final de compra con descuento
def calcular_compra():
    try:
        precio = float(input("Precio original del artículo: "))
        tiene_cupon = input("¿Tienes cupón de descuento? (si/no): ").lower()
        
        if tiene_cupon == "si":
            descuento = float(input("Valor del cupón: "))
            if descuento > 0:
                precio_final = precio - descuento
            else:
                precio_final = precio
        else:
            precio_final = precio
            
        print(f"El precio final de la compra es: {precio_final}€")
    except ValueError:
        print("Error: Introduce valores numéricos válidos.")


# ===================== PRUEBAS / DEMO =====================
# Esta sección es para comprobar que todo funciona correctamente

if __name__ == "__main__":
    print("=" * 60)
    print("PRUEBAS DE LAS KATAS")
    print("=" * 60)
    
    # Kata 1
    print("\n--- KATA 1 ---")
    print("Ej1:", frecuencia_letras("hola mundo"))
    print("Ej2:", doble_valores([1, 2, 3, 4, 5]))
    print("Ej3:", buscar_palabra(["casa", "coche", "gato", "casita"], "cas"))
    print("Ej4:", diferencia_listas([10, 20, 30], [1, 2, 3]))
    print("Ej5:", calcular_estado([7, 8, 6, 9]))
    print("Ej6:", factorial(5))
    print("Ej7:", tuplas_a_strings([(1, 2), (3, 4)]))
    print("Ej9:", filtrar_mascotas(["Perro", "Tigre", "Gato", "Oso"]))
    
    try:
        print("Ej10:", promedio([1, 2, 3]))
        promedio([])
    except ListaVaciaError as e:
        print("Ej10 (lista vacía):", e)
    
    print("Ej12:", longitud_palabras("Hola mundo cruel"))
    print("Ej13:", mayus_minus("aab"))
    print("Ej14:", empieza_por(["casa", "coche", "gato"], "c"))
    print("Ej15:", suma_3(10))
    print("Ej16:", palabras_largas(["hola", "adiós", "casita"], 4))
    print("Ej17:", digitos_a_numero([5, 7, 2]))
    
    estudiantes = [
        {"nombre": "Ana", "edad": 20, "calificacion": 95},
        {"nombre": "Luis", "edad": 22, "calificacion": 85},
        {"nombre": "Eva", "edad": 21, "calificacion": 92}
    ]
    print("Ej18:", mejores_estudiantes(estudiantes))
    print("Ej19:", filtrar_impares([1, 2, 3, 4, 5, 6]))
    print("Ej20:", solo_enteros([1, "hola", 3.5, 4, True, "mundo"]))
    print("Ej21:", cubo(3))
    print("Ej22:", producto_total([1, 2, 3, 4]))
    print("Ej23:", concatenar_palabras(["Hola", "mundo", "cruel"]))
    print("Ej24:", diferencia_total([10, 3, 2]))
    print("Ej25:", contar_caracteres("Hola"))
    
    # Kata 2
    print("\n--- KATA 2 ---")
    print("Ej26:", resto(10, 3))
    print("Ej27:", promedio_lista([10, 20, 30]))
    print("Ej28:", primer_duplicado([1, 2, 3, 2, 4]))
    print("Ej29:", enmascarar("1234567890"))
    print("Ej30:", son_anagramas("roma", "amor"))
    
    empleados = [
        {"nombre": "Juan Pérez", "puesto": "Desarrollador"},
        {"nombre": "María López", "puesto": "Diseñadora"}
    ]
    print("Ej32:", buscar_puesto("Juan Pérez", empleados))
    print("Ej32:", buscar_puesto("Pedro", empleados))
    print("Ej33:", sumar_listas([1, 2, 3], [10, 20, 30]))
    
    # Caso de uso Arbol
    mi_arbol = Arbol()
    mi_arbol.crecer_tronco()
    mi_arbol.nueva_rama()
    mi_arbol.crecer_ramas()
    mi_arbol.nueva_rama()
    mi_arbol.nueva_rama()
    mi_arbol.quitar_rama(2)
    print("Ej34:", mi_arbol.info_arbol())
    
    # Caso de uso UsuarioBanco
    alicia = UsuarioBanco("Alicia", 100, True)
    bob = UsuarioBanco("Bob", 50, True)
    bob.agregar_dinero(20)
    bob.transferir_dinero(alicia, 80)
    alicia.retirar_dinero(50)
    print(f"Ej35 - Alicia saldo: {alicia.saldo}, Bob saldo: {bob.saldo}")
    
    # Kata 3
    print("\n--- KATA 3 ---")
    texto_ejemplo = "hola mundo hola python hola"
    print("Ej37 contar:", procesar_texto(texto_ejemplo, "contar"))
    print("Ej37 reemplazar:", procesar_texto(texto_ejemplo, "reemplazar", "hola", "adiós"))
    print("Ej37 eliminar:", procesar_texto(texto_ejemplo, "eliminar", "mundo"))
    print("Ej38:", momento_del_dia(15))
    print("Ej39:", calificacion_texto(85))
    print("Ej40 rectángulo:", calcular_area("rectangulo", (5, 3)))
    print("Ej40 círculo:", calcular_area("circulo", (4,)))
    print("Ej40 triángulo:", calcular_area("triangulo", (6, 4)))
    
    print("\n" + "=" * 60)
    print("FIN DE LAS PRUEBAS")
    print("=" * 60)