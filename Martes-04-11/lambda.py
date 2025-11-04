""" def area(A, B):
    return (B*A)/2

print(area(5,5))
print(area.__doc__)

area2 = lambda b, a:(b*a)/2
print (area2)

 """
 
 
""" numeros = [1, 2, 3, 4, 5]
filtrar = filter(lambda x:x>3, numeros)
print(list(filtrar))
 
 
 elevar = map(lambda x:x**2, numeros)
 print(list(elevar)) """
 
 
 #Regrex
 
""" import re 
cadena = "Loco, oiga, mire y vea, usted está en Cali para que vea. Oiga, mire y vea, usted está en Cali para que vea."
#print(re.search("loco", cadena))
patron = r"\b\\w*"
result = re.findall(patron, cadena)
print(result)
cambio = re.sub(r"\s", "/", cadena)
print(cambio)
partes = cadena.split()
print(partes)
 """


import re 

usuarios_registrados = {
    "juan123@gmail.com": "Juan Pérez",
    "maria456@gmail.com": "María Gómez",
    "carlos789@gmail.com": "Carlos Ruiz"
}

patron = r"^[a-zA-Z0-9._+]+@gmail\.com$"

#solicitar correo al usuario.
correo = input("Por favor, Ingresa tu Correo: ")

if re.match(patron,correo):
    print("El Correo Es Válido. ")
    
    if correo in usuarios_registrados:
        print(f"Usuario Encontrado: {usuarios_registrados[correo]}")
    else:
        print("Correo No Registrado.")
else:
    print("Formato No Válido.")



"""
if re.match(correo_patron, correo):
    print("el correo tiene un formato válido.")
    

 """



