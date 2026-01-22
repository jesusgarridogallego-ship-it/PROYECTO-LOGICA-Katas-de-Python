from functools import reduce

# 1. Escribe una función que reciba una cadena de texto como parámetro y devuelva un diccionario con las frecuencias de cada letra en la cadena. Los espacios no deben ser considerados.
def frecuencia_letras(texto):
    texto = texto.replace(" ", "").lower()
    frecuencias = {}

    for letra in texto:
        if letra in frecuencias:
            frecuencias[letra] += 1
        else:
            frecuencias[letra] = 1

    return frecuencias

# 2. Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map()
def doble_lista(lista):
    return list(map(lambda x: x * 2, lista))

# 3. Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe devolver una lista con todas las palabras que contengan la 
# palabra objetivo.
def filtrar_palabras(lista, objetivo):
    return [p for p in lista if objetivo in p]

# 4. Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map()
def diferencia_listas(l1, l2):
    return list(map(lambda x, y: x - y, l1, l2))

# 5. Escribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado que por defecto es 5. La función debe calcular la media de los números en 
# la lista y determinar si la media es mayor o igual que nota aprobado. Si es así, el estado será "aprobado", de lo contrario, será "suspenso". La función debe devolver una tupla 
# que contenga la media y el estado.
def evaluar_media(notas, nota_aprobado=5):
    media = sum(notas) / len(notas)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return media, estado

# 6. Escribe una función que calcule el factorial de un número de manera recursiva.
def factorial(n):
    if not isinstance(n, int) or n < 0:
        raise ValueError("El número debe ser un entero mayor o igual que 0")

    if n == 0:
        return 1

    return n * factorial(n - 1)

# 7. Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map()
def tuplas_strings(lista_tuplas):
    return list(map(str, lista_tuplas))

# 8.  Escribe un programa que pida al usuario dos números e intente dividirlos. Si el usuario ingresa un valor no numérico o intenta dividir por cero, maneja esas excepciones de 
# manera adecuada. Asegúrate de mostrar un mensaje indicando si la división fue exitosa o no.
def division():
    try:
        a = float(input("Introduce el primer número: "))
        b = float(input("Introduce el segundo número: "))
        resultado = a / b
    except ValueError:
        print("Error: debes introducir valores numéricos.")
    except ZeroDivisionError:
        print("Error: no se puede dividir entre cero.")
    else:
        print("Resultado:", resultado)
        print("La división se realizó correctamente.")

# 9. Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España. La lista de mascotas 
# a excluir es ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"].Usa la función filter()
def filtrar_mascotas(mascotas):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    return list(filter(lambda m: m not in prohibidas, mascotas))

# 10. Escribe una función que calcule el promedio de una lista. Si la lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente
def usar_promedio(lista):
    try:
        return promedio(lista)
    except ListaVaciaError as e:
        print("Error controlado:", e)
        return None

# 11. Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un valor no numérico o un valor fuera del rango esperado 
# (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.
def pedir_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            raise ValueError("Edad fuera de rango")
        return edad
    except ValueError as e:
        print("Error:", e)
        return None

# 12. Genera una función que devuelva la longitud de cada palabra de una frase. Usa la función map()
def longitud_palabras(frase):
    return list(map(len, frase.split()))

# 13. Genera una función la cual, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no pueden estar repetidas.
# Usa la función map()
def letras_may_min(conjunto):
    return list(map(lambda x: (x.upper(), x.lower()), set(conjunto)))

# 14. Crea una función que retorne las palabras que comiencen por una letra en especifico. Usa la función filter()
def empieza_por(lista, letra):
    return list(filter(lambda p: p.startswith(letra), lista))

# 15. Crea una función lambda que sume 3 a cada número de una lista dada.
suma_tres = lambda lista: list(map(lambda x: x + 3, lista))

# 16. Escribe una función que tome una cadena de texto y un número entero n como parámetros y devuelva una lista de todas las palabras que sean más largas que n. 
# Usa la función filter()
def palabras_largas(texto, n):
    return list(filter(lambda p: len(p) > n, texto.split()))

# 17. Crea una función que tome una lista de dígitos y devuelva el número correspondiente. Por ejemplo, [5,7,2] corresponde al número quinientos setenta y dos (572). 
# Usa la función reduce()
def lista_a_numero(lista):
    return reduce(lambda x, y: x * 10 + y, lista)

# 18.  Escribe un programa en Python que cree una lista de diccionarios que contenga información de estudiantes (nombre, edad, calificación) y use la función filter para 
# extraer a los estudiantes con una calificación mayor o igual a 90. Usa la función filter()
def filtrar_estudiantes(estudiantes):
    return list(filter(lambda e: e["calificacion"] >= 90, estudiantes))

# 19. Crea una función lambda que filtre los números impares de una lista dada.
impares = lambda lista: list(filter(lambda x: x % 2 != 0, lista))

# 20.  Para una lista con elementos tipo integer y string obtén una nueva lista sólo con los valores int. Usa la función filter()
def solo_enteros(lista):
    return list(filter(lambda x: isinstance(x, int), lista))

# 21. Crea una función lambda que calcule el cubo de un número  dado mediante una función lambda.
cubo = lambda x: x ** 3

# 22. Dada una lista numérica, obtén el producto total de los valores de dicha lista. Usa la función reduce()
def producto_total(lista):
    return reduce(lambda x, y: x * y, lista)

# 23. Concatena una lista de palabras. Usa la función reduce()
def concatenar(lista):
    return reduce(lambda x, y: x + y, lista)

# 24. Calcula la diferencia total en los valores de una lista. Usa la función reduce()
def diferencia_total(lista):
    return reduce(lambda x, y: x - y, lista)

# 25. Crea una función que cuente el número de caracteres de una cadena de texto dada.
def contar_caracteres(texto):
    return len(texto)

# 26. Crea una función lambda que calcule el resto de una división entre dos numeros dados.
resto = lambda a, b: a % b

# 27. Crea una función que calcule el promedio de una lista de números.
def promedio_simple(lista):
    return sum(lista) / len(lista)

# 28. Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.
def primer_duplicado(lista):
    vistos = set()
    for e in lista:
        if e in vistos:
            return e
        vistos.add(e)
    return None

# 29. Crea una función que convierta una variable en una cadena de texto y enmascare todos los caracteres  con el carácter '#', excepto los últimos cuatro.
def enmascarar(valor):
    s = str(valor)
    if len(s) <= 4:
        return s
    return "#" * (len(s) - 4) + s[-4:]

# 30. Crea una función que determine si dos palabras son anagramas, es decir, si están formadas por las mismas letras pero en diferente orden.
def anagramas(p1, p2):
    return sorted(p1) == sorted(p2)

# 31. Crea una función que solicite al usuario ingresar una lista de nombres y luego solicite un nombre para buscar en esa lista. Si el nombre está en la lista, se imprime un 
# mensaje indicando que fue encontrado, de lo contrario, se lanza una excepción.
def buscar_nombre(lista):
    try:
        nombre = input("Nombre a buscar: ")
        if nombre not in lista:
            raise ValueError("Nombre no encontrado")
        print("Nombre encontrado")
    except ValueError as e:
        print("Error:", e)

# 32. Crea una función que tome un nombre completo y una lista de empleados, busque el nombre completo en la lista y devuelve el puesto del empleado si está en la lista, de lo 
# contrario, devuelve un mensaje indicando que la persona no trabaja aquí.
def buscar_empleado(nombre, empleados):
    return empleados.get(nombre, "No trabaja aquí")

# 33. Crea una función lambda que sume elementos correspondientes de dos listas dadas.
suma_listas = lambda l1, l2: list(map(lambda x, y: x + y, l1, l2))

# 34. Crea la clase Arbol , define un árbol genérico con un tronco y ramas como atributos. Los métodos disponibles son: crecer_tronco , nueva_rama , crecer_ramas , quitar_rama e 
# info_arbol . El objetivo es implementar estos métodos para manipular la estructura del árbol.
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

    def quitar_rama(self, pos):
        self.ramas.pop(pos)

    def info_arbol(self):
        return {
            "tronco": self.tronco,
            "num_ramas": len(self.ramas),
            "ramas": self.ramas
        }

# 36. Crea la clase UsuarioBanco ,representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta corriente. Proporciona métodos para realizar operaciones como 
# retirar dinero, transferir dinero desde otro usuario y agregar dinero al saldo.
class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        if not self.cuenta_corriente:
            raise Exception("No tiene cuenta corriente")
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")
        if cantidad > self.saldo:
            raise ValueError("Saldo insuficiente")
        self.saldo -= cantidad

    def transferir_dinero(self, otro, cantidad):
        self.retirar_dinero(cantidad)
        otro.agregar_dinero(cantidad)

    def agregar_dinero(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")
        self.saldo += cantidad

# 37.  Crea una función llamada procesar_texto que procesa un texto según la opción especificada: reemplazar_palabras , procesar_texto .contar_palabras , eliminar_palabra. 
# Estas opciones son otras funciones que tenemos que definir primero y llamar dentro de la función
def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        return reemplazar_palabras(texto, *args)
    elif opcion == "eliminar":
        return eliminar_palabra(texto, *args)
    else:
        raise ValueError("Opción no válida")

# 38. Genera un programa que nos diga si es de noche, de día o tarde según la hora proporcionada por el usuario.
def momento_del_dia(hora):
    if 6 <= hora < 12:
        return "día"
    elif 12 <= hora < 20:
        return "tarde"
    else:
        return "noche"

# 39.  Escribe un programa que determine qué calificación en texto tiene un alumno en base a su calificación numérica. 
def calificacion_texto(nota):
    if nota < 70:
        return "insuficiente"
    elif nota < 80:
        return "bien"
    elif nota < 90:
        return "muy bien"
    return "excelente"

# 40. Escribe una función que tome dos parámetros: figura (una cadena que puede ser "triangulo", "rectangulo" o "circulo") y datos (una tupla con los datos necesarios 
# para calcular el área de la figura).
def area(figura, datos):
    if figura == "rectangulo":
        return datos[0] * datos[1]
    elif figura == "circulo":
        return 3.1416 * datos[0] ** 2
    elif figura == "triangulo":
        return (datos[0] * datos[1]) / 2

# 41. En este ejercicio, se te pedirá que escribas un programa en Python que utilice condicionales para determinar el monto final de una compra en una tienda en línea, después
# de aplicar un descuento. 
def compra_con_descuento():
    try:
        precio = float(input("Precio original: "))
        cupon = input("¿Tienes cupón? (si/no): ")

        if cupon.lower() == "si":
            descuento = float(input("Valor del descuento: "))
            if descuento <= 0 or descuento > precio:
                raise ValueError("Descuento no válido")
            precio -= descuento

        print("Precio final:", precio)

    except ValueError as e:
        print("Error:", e)
