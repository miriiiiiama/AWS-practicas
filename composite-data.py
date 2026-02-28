# la libreria csv nos permite trabjar con archivos separados por 
import csv

#la libreria copy nos permite tomar datos de un archivo y usarlos dentro de un programa 
import copy

#se crea el diccionatio llamado myVehicule

myVehicle = {
    "vin" : "<empty>",
    "make" : "<empty>" ,
    "model" : "<empty>" ,
    "year" : 0,
    "range" : 0,
    "topSpeed" : 0,
    "zeroSixty" : 0.0,
    "mileage" : 0
}


#se crea un ciclo for para imprimir cada una de las claves valor 
for key, value in myVehicle.items():
    #se imprime la clave : valor
    print("{} : {}".format(key,value))
    
 #se crea la lista myInventoryList
myInventoryList = []
  
with open('car_fleet.csv') as csvFile:
    csvReader = csv.reader(csvFile, delimiter=',')  
    lineCount = 0  
    for row in csvReader:
        if lineCount == 0:
            print(f'Column names are: {", ".join(row)}')  
            lineCount += 1  
        else:  
            print(f'vin: {row[0]} make: {row[1]}, model: {row[2]}, year: {row[3]}, range: {row[4]}, topSpeed: {row[5]}, zeroSixty: {row[6]}, mileage: {row[7]}')  
            currentVehicle = copy.deepcopy(myVehicle)  
            currentVehicle["vin"] = row[0]  
            currentVehicle["make"] = row[1]  
            currentVehicle["model"] = row[2]  
            currentVehicle["year"] = row[3]  
            currentVehicle["range"] = row[4]  
            currentVehicle["topSpeed"] = row[5]  
            currentVehicle["zeroSixty"] = row[6]  
            currentVehicle["mileage"] = row[7]  
            myInventoryList.append(currentVehicle)  
            lineCount += 1  
    print(f'Processed {lineCount} lines.')
  
  

#se crea un for para imprimir cada vehiculo de la lista 
for myCarProperties in myInventoryList:
    #se imprimen los datos de cada vehiculo
    for key, value in myCarProperties.items():
        #se imprime la llave : valor
        print("{} : {}".format(key,value))
        #se imprime un separador 
        print("-----")
    