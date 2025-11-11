"""  # Bucle para seguir pidiendo el nombre hasta que sea válido
while True:
    nombre = input("Ingresa tu nombre: ")

    # Revisamos cada carácter del nombre
    if all(c.isalpha() or c == " " for c in nombre):
        print("✅ Nombre válido:", nombre)
        break  # sale del bucle si todo está bien
    else:
        print("❌ Error: No se permiten números ni caracteres especiales. Intenta de nuevo.")
 """