import sys # Importa el módulo sys, que proporciona acceso a algunas variables y funciones relacionadas con el sistema operativo y la ejecución del programa.
edad = int(input("Ingrese su edad: "))
if edad >= 18:
    print("Eres mayor de edad.")
elif edad == 18:
    print("Tienes exactamente 18 años.")
else:
    print("Eres menor de edad.")
    
for i in range(5, -1, -1): # El rango va desde 5 hasta -1 (exclusivo) con un paso de -1, lo que significa que se imprimirá 5, 4, 3, 2, 1 y 0.
    print(i)
for i in range(0, 10, 2): # El rango va desde 0 hasta 10 (exclusivo) con un paso de 2, lo que significa que se imprimirá 0, 2, 4, 6 y 8.
   print(i)
   
   sys.exit() # Detiene la ejecución del programa inmediatamente. Cualquier código después de esta línea no se ejecutará.