#imprima el texto “Evaluación N°1 Programación y Redes Virtualizadas” y los nombres de los integrantes de la evaluación.
print("Evaluación N°1 Programación y Redes Virtualizadas")
print("Ignacio Gutierrez")
print("Iorkaett Risso")
#Crear un script en Python que solicite información como el nombre, apellido, Código-sección y sede. La información debe aparecer en pantalla.
nombre=input("Ingrese su nombre: ")
apellido=input("Ingrese su apellido: ")
seccion=input("Ingrese el código de la sección: ")
sede=input("Ingrese la sede: ")
print(nombre, " ",apellido," ",seccion," ", sede)
#Crear un script en Python que al momento que un usuario introduzca el número de ACL IPv4, señale si es una ACL Estándar, Extendida o el número no corresponde a una lista de acceso.
numero=int(input("Ingrese el numero de ACL a consultar: "))
if numero>= 1 and numero<=99:
    print("El numero corresponde a un ACL ESTANDAR")
elif numero >=100 and numero <=199:
    print("El numero corresponde a un ACL EXTENDIDA")
else:
    print("El numero ingresado no corresponde a ACL ESTANDAR o ACL ESTENDIDA")