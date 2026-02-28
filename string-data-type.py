#creamos una variable myString y dentro del texto guardamos texto 
myString = "This is a string."

#imprimimos el valor de la variabel myString
print(myString)

#imprimimos el tipo de dato de la variable myString
print(type(myString))

#imprimimos el valor de la variable, un texto y el tipo de la variable 
print(myString + " is of the data type " + str(type(myString)))

#creamos la variable firstSting y dentro de ella guardamos el valor "water"
firstString = "water"

#Creamos la variable "seconString" y le guardamos el valor "fall"
secondString = "fall"

#creamos la varibale  y dentro de ella guardamos el valor concatenado (unido) de las dos primeras variables 
thirdString = firstString + secondString

#imprimimos el valor de la variable thirdString
print(thirdString)

#creamos la variable name y usnado la funcion input() vamos a almacenar la que escriba el usuario en consola 
name = input("What is your name? ")

#imprimimos el valor de la variable name 
print(name)

#creamos la variable color y usando la funcion input()vamos a almacenar lo que escriba el ususio por consola 
color = input("What is your favorite color?  ")

#creamos la variable animal y usando la funcion input()vamos a almacenar lo que escriba el ususio por consola 
animal = input("What is your favorite animal?  ")

#para imprimir usando forma vamos a pone un corchete por cada variable y el format va a poer el valor de las variable en el orden que las estaos usando 
print("{}, you like a {} {}!".format(name,color,animal))