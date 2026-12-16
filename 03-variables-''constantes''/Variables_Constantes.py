'''Variables'''
#Una Variable, como su propio nombre indica, contiene un Dato, un Dato/Valor que puede cambiar.
#A que me refiero? Veamos un Ejemplo.
#Imaginemos que tenemos un programa que cuenta a las persona que entran y salen y creamos una variable que almacena a la cantidad de personas.
cantidad_de_personas = 150
print(cantidad_de_personas)
#En un inicio hay 150 personas pero despues se suman 20 personas, que hacemos? Bueno, solo actualizamos el valor de la variable.
cantidad_de_personas = 170
print(cantidad_de_personas)
#Ahora la variable contiene 170 en vez de 150.
#Despues 10 personas decidieron irse, entonces, actualizamos el valor.
cantidad_de_personas = 160
print(cantidad_de_personas)
#Ya viste por que se llaman "Variables"? Se llaman asi dado que su valor cambia. (Mas explicacion en el README).
''' "Constantes" '''
#Una constante es una Variable cuyo valor no puede ser modificado, o almenos en Python, no deberia de modificarse.
'''En Python NO existen las constantes como tal, por eso use "" en la palabra constantes.
En que caso deberiamos de usar constantes? Bueno, en casos donde sepas que el dato o valor de la variable es fijo,
por ejemplo, pi, su valor siempre sera 3.14.'''
#Entonces, si no existen las constantes en python, como puedo Resguardar un valor fijo que no deberia de ser modificado?
'''Entre programadores de PY se sabe que una variable puede ser usada como una "constante" y que su valor no deberia de ser
modificado siguiendo la siguiente "regla", (Por que si, el valor pueden modificarlo si quieren, Python no los detiene ya que para Python
es una variable normal) lo que los programadores de Python hacemos es poner TODO el nombre de la variable
en MAYUSCULAS. Asi sabemos que el valor de esa variable/constante NO debe de ser modificado. Como digo, es
una regla entre programadores de Python, no una regla del lenguaje, asi que, si queremos hacer una constante
para guardar un valor que no queremos o no deberia de cambiar, pon el nombre de la variable en mayusculas.'''
#Ejemplo
PI = 3.14 #Incluso podrias poner un comentario asi para volver a afirmar que no deberia de ser modificado
print(PI)
DIAS_SEMANA = 7
print(DIAS_SEMANA)
DIAS_ANO = 365
print(DIAS_ANO)
MINUTOS_HORA = 60
print(MINUTOS_HORA)
#Mas notas en el README