#se usa la libreria RE para trabajar con expresiones regulares 
import re 

#abrimos el archivo de texto
with open ("preproinsulin-seq.txt", "r" ) as f:
    
    #leemos todo el contenido del archico 
    raw_data = f.read()

#eliminar el ORIGIN//
clean_data = re.sub(r"\bORIGIN\b", "", raw_data, flags=re.IGNORECASE)

#ELIMINAR EL TERMINANDOR DE REGISTRO
clean_data =clean_data.replace("//", "")

#eliminar cualquier cosa que no sea letra 
clean_data = re.sub(r"[^A-Za-z]", "", clean_data)

#convertimos todo a minusculas
clean_data = clean_data.lower()

#abrir nuevamente el archivo de prepoinsulina 
with open ("preproinsulin-seq.txt", "w" ) as f:
    #limpiamos el archivo
    f.write(clean_data)
  
  #calculamos la longitud de prepoinsulina   
print("longitud prepoinsulina = ", len(clean_data))

#si la secuencia no tiene 110 caracteres nos salimos del programa 
if len(clean_data) != 110:
    print("error, la secuencia no tienen 110 caracteres")
    exit()
    
#extraemos los primeros 24 caracteres 
lsinsulin = clean_data[0:24]

#extraemos del caracter 25 al 54
binsulin = clean_data[24:54]

#extraemos del caracter 55 al 89
cinsulin = clean_data[54:89]

#extraemos del caracter 90 al 110
ainsulin = clean_data[89:110]

#creamos los diferentes archivos 
with open("lsinsulin-seq-clean.txt", "w") as  f:
    f.write(lsinsulin)
    
with open("binsulin-seq-clean.txt", "w") as  f:
    f.write(binsulin)
    
with open("cinsulin-seq-clean.txt", "w") as  f:
    f.write(cinsulin)
    
with open("ainsulin-seq-clean.txt", "w") as  f:
    f.write(ainsulin)
    
#verificamos el tamaño de caracteres 
print("lsinsulin = ", len(lsinsulin))

print("binsulin = ", len(binsulin))

print("cinsulin = ", len(cinsulin))

print("ainsulin = ", len(ainsulin))

insulin = binsulin + ainsulin
#total de insulina 
print("insulina procesada = ", len (insulin))

#secuencia de la insulina 
print("secuencia de la insulina = ", insulin)



