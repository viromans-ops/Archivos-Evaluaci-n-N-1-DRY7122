numero = input("Escribe un numero de ACL y presiona Enter: ")
print("Has ingresado la ACL numero: " + numero)

acl = int(numero)
if (acl >= 1 and acl <= 99) or (acl >= 1300 and acl <= 1999):
    print("Resultado: Es una ACL Estandar.")
elif (acl >= 100 and acl <= 199) or (acl >= 2000 and acl <= 2699):
    print("Resultado: Es una ACL Extendida.")
else:
    print("Resultado: No corresponde a una ACL.")