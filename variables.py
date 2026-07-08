'''Una variable es un espacio reservado en la memoria de un programa que almacena un dato. Ese espacio tiene un nombre (identificador) que permite acceder al valor almacenado para leerlo o modificarlo durante la ejecución del programa.

Dependiendo del lenguaje de programación, una variable también posee un tipo de dato, el cual determina qué clase de información puede almacenar (números, texto, fechas, valores booleanos, objetos, etc.).

Las variables permiten que los programas trabajen con información dinámica que cambia conforme el usuario interactúa con el sistema.'''

puntosHp = 100 
''' Variable que almacena los puntos de vida del jugador'''
puntosMana = 50 
''' Variable que almacena los puntos de maná del jugador'''

print("Puntos de de vida: " + str(puntosHp)) 
''' Mostramos los puntos de vida restantes'''
print("Puntos de mana: " + str(puntosMana)) 
''' Mostramos los puntos de mana restantes'''

print("Despues de la pelea, el jugador pierde 20 puntos de vida y 10 puntos de mana")
puntosHp = puntosHp - 20 
''' Actualizamos los puntos de vida del jugador'''
puntosMana = puntosMana - 10 
''' Actualizamos los puntos de mana del jugador'''
print("Puntos de de vida restantes: " + str(puntosHp)) 
''' Mostramos los puntos de vida restantes'''
print("Puntos de mana restantes: " + str(puntosMana)) 
''' Mostramos los puntos de mana restantes'''

