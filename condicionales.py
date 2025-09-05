nombre = input("Ingrese el nombre: ")
apellido = input("Ingrese el apellido: ")
edad = int(input("Ingrese la edad: "))
sexo = input("Ingrese el sexo (Masculino/Femenino): ")

if edad >= 18:
    print(nombre, apellido, "es mayor de edad.")
else:
    print(nombre, apellido, "es menor de edad.")

if sexo.lower() == "masculino":
    print(nombre, apellido, "es un Hombre.")
else:
    print(nombre, apellido, "es una Mujer.")
