'''Variables Y Tipos de Datos'''
'''Tipos De Datos'''
#Existen 3 tipos de datos principales, str (string), int (entero) y float (flotante) y bool (True or False)
#str: Cadena de texto, es un dato que representa texto, asi sean letras, simbolos o incluso numeros, OJO, todo escrito en comillas, python reconoce un dato como string cuando esta adentro de "Comillas" o 'Comillas'.
#int: Un Numero entero sin decimales, ya sea un 5, 60, 67, 99, etc.
#float: Un Numero con decimales o un residuo decimal, ya sea un 67.77, 8.99, .99 o incluso un 1.0
#bool: Un tipo de dato que solo tiene dos respuestas, True o False, sirve para procesos de automatizacion que no veremos ahora.
'''Variables'''
#Una Variable es un contenedor que contiene un Dato. Un Dato se almacena en una Variable para poder ser USADO, si no es practicamente inservible por si solo.
'''Primero pensamos un nombre que le vamos a asignar al contenedor del dato (variable), por ejemplo, si tu dato es el nombre de una persona,
el nombre de la variable tendria que ser "nombre" y posteriormente asignarle el nombre (Dato), la variable tiene que tener un nombre ALUSIVO al Dato para mayor organizacion y facilidad al leer el codigo'''
#Estructura: <nombre de la variable> <=> <Dato>
#Ejemplo: nombre = "Juan Pablo"
'''Ahora Representare los 3 tipos de datos en 3 variables'''
#str
nombre = "Juan Pablo"
#int
edad = 18
#float
dinero_en_cartera = 568.50
'''Notaste ese "_"? mas arriba dije que podiamos pensar un
nombre para el dato, mas sin embargo, hay reglas que seguir para poder poner un nombre'''
#Reglas para Nombrar una Variable
#1-NO puede empezar con un numero, ejemplo: 1regla. INCORRECTO, dara error. (OJO, si se pueden usar numeros pero no iniciar con un numero)
#2-NO puedes poner espacios en el nombre de una variable, ejemplo: nom bre. INCORRECTO.
#3-NO puedes usar caracteres especiales como #,%,$,*, -, etc. OJO, el unico caracter especial que puedes usar (normalmente se usa como espacio o separador entre palabras es el que use _)
#4-NO puedes usar palabras Reservadas de un lenguaje como nombre de variable, ejemplo: while, true, false, if, for, etc. (Son palabras como se ven, reservadas como comando para hacer una funcion especifica en el programa, por lo cual no se puede usar su nombre para contener una variable)
#Dato: print no es una palabra reservada, por lo cual en teoria podrias usarla como contenedor de una variable pero si lo haces, despues no podras usarla para imprimir en pantalla nada, asi que es inviable jeje.
'''Ejemplo de Variables y COMO saber que tipo de dato es una variable'''
#Imaginemos en un caso hipotetico donde estamos revisando codigo y encontramos una variable llamada "x" y no podemos ver su valor, como sabemos que tipo de Dato almacena?
#Aqui entra "type" este comando nos ayuda a saber que tipo de dato es una variable, vamos a verlo...
x = 26 #Imaginemos que no sabemos que tipo de dato tiene nuestra variable llamada "x"
print(type(x))
#Primero llamamos a print para que nos escriba en consola el resultado, despues type, este comando ve que dato es y dice que tipo de Dato es con el print y posteriormente el nombre de la variable y Wuala!
#Nos dice en la consola que es un dato tipo "int" osea un entero!
'''Ejemplo'''
apellido = "Chavez Iraheta"
anio_nacimiento = 2008
#la Ñ tambien es un caracter especial
residuo_dinero_en_cartera = .50
print(nombre)
print(apellido)
print(type(nombre))
print(type(apellido))
print(edad)
print(anio_nacimiento)
print(type(edad))
print(type(anio_nacimiento))
print(dinero_en_cartera)
print(type(dinero_en_cartera))
print(residuo_dinero_en_cartera)
print(type(residuo_dinero_en_cartera))
'''DATO'''
'''En python para llamar a las variables se usa un metodo que use al mencionar
variables con espacios y es el metodo snake_case y es el que se usa en python, no es una regla del programa
es una regla para tener mas legibilidad entre programadores de python, Ejemplo:edad_nacimiento. todo en minuscula
y separando con guiones bajo, En otros lenguajes usan su propio modo de llamar variables'''