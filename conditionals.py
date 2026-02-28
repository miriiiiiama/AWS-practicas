#Creamos la variable userReply y en ella guardamos lo que escribe el usuario
userReply = input("Do you need to ship a package? (Enter yes or no) ")

#Si lo que hay dentro de la variable userReply es exactamente a "yes"
if userReply == "yes":
    # imprime que nos puede ayudar
    print("We can help you ship that package!")
#De lo contrario dice que no
else:
    print("Please come back when you need to ship a package. Thank you.")

#En la variable userReply vamos a guardar una de estas opciones stamps, envelope, or copy, que deben de ser escritas en la consola. Si no se escribe ninguna de ellas imprimimos un mensaje de despedida
userReply = input("Would you like to buy stamps, buy an envelope, or make a copy? (Enter stamps, envelope, or copy) ")

#Si userReply es exactamente igual a stamps imprime el mensaje con stamps
if userReply == "stamps":
    print("We have many stamp designs to choose from.")
    
#Si userReply es exactamente igual a envelope imprime el mensaje con envelope
elif userReply == "envelope":
    print("We have many envelope sizes to choose from.")

#Si userReply es exactamente igual a copy imprime el mensaje con copy
elif userReply == "copy":
    # Se crea la variable copies y se almacena el numero de copias que desea crear el usuario
    copies = input("How many copies would you like? (Enter a number) ")
    #Imprime el número de copies
    print("Here are {} copies.".format(copies))
    
else:
    #Se imprime el mensaje de despedida
    print("Thank you, please come again.")
