
#para crear una lista se usan []
#creamos la lista myFruitList y dentro de ella guardamos las sifuientes furtas "apple", "banana", "cherry"
myFruitList = ["apple", "banana", "cherry"]

#imprimimos la lista de frutas completas
print(myFruitList)

#imprimimos el tipo de dato que es myFruitList
print(type(myFruitList))

#Imprimimos el valor que esta en la primera posicion de la lista myFruit list (este valor es "apple")
print(myFruitList[0])

#Imprimimos el valor que esta en la segunda posicion de la lista myFruit list (este valor es "banana")
print(myFruitList[1])

#Imprimimos el valor que esta en la tercera posicion de la lista myFruit list (este valor es "cherry")
print(myFruitList[2])

#vamos a cambiar el valos d ela lista en la pasicion 2 que antes era cherry y ahora es orange 
myFruitList[2] = "orange"

#imprimimos la lista completa con el cambio 
print(myFruitList)

#para crear una tupla sse usan parentesis ()
#creamos una tupla usando myFinalAnswerTuple
myFinalAnswerTuple = ("apple", "banana", "pineapple")

#imprimimos la tupla completa
print(myFinalAnswerTuple)

#imprimimosl el tipo de dato de la tupla 
print(type(myFinalAnswerTuple))

#imprimos el primer valor de la tupla que seria "apple"
print(myFinalAnswerTuple[0])

#imprimos el segundo valor de la tupla que seria "apple"
print(myFinalAnswerTuple[1])

#imprimos el tercer valor de la tupla que seria "apple"
print(myFinalAnswerTuple[2])

# Para crear un diccionario se utilizan {} y dentro de ellas se va a crear una clave y un valor. La clave y el valor van separados por : y luego de cada clave:valor se separa del siguiente usando ,
# Creamos el diccionario myFavoriteFruitDictionary con las siguientes claves "Akua", "Saanvi", "Paulo" y sus correspondientes valores "apple", "banana", "pineapple"
myFavoriteFruitDictionary = {
  "Akua" : "apple",
  "Saanvi" : "banana",
  "Paulo" : "pineapple"
}

#imprimimos el dicionario completo 
print(myFavoriteFruitDictionary)

#imprimimos el tipo de variable de myFavoriteFruitDictionary
print(type(myFavoriteFruitDictionary))

#imprimos el valor de la clave Akua 
print(myFavoriteFruitDictionary["Akua"])

#imprimos el valor de la clave Saanvi
print(myFavoriteFruitDictionary["Saanvi"])

#imprimos el valor de la clave Paulo
print(myFavoriteFruitDictionary["Paulo"])