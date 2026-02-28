#se crea la lista myMixedTypeList en la cual se guardan diferentes tipos de datos
myMixedTypeList = [45, 290578, 1.02, True, "My dog is on the bed.", "45"]

#el ciclo for se encarga de mirar cada uno de los elementos de la lista
for item in myMixedTypeList:
    #en esta impresion se van a mostrar cada uno de los elmentos de la lista primerp su valor y luego el tipo de dato 
    print("{} is of the data type {}".format(item,type(item)))