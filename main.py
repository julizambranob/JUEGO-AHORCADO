#Importar dependencias
import random # Es nativa de python
from src.list_words import Temas # Importo los temas desde list_words.py
from src.animation import Ahorcado_estados # Importo los estados del ahorcado desde animation.py

temas=Temas
ahorcado_estados=Ahorcado_estados

# Mostrar menú
print("Bienvenido al juego del Ahorcado")
print("Elige una temática: ")

for clave, valor in temas.items():
    print(f"{clave}. {valor['nombre']}")

# Selección de temática
opcion = input("Ingresa el número de la temática: ")

while opcion not in temas:
    opcion = input("Opción inválida. Intenta de nuevo: ")

# Seleccionar palabra aleatoria
palabra = random.choice(temas[opcion]["palabras"])
palabra_oculta = ["_"] * len(palabra)
intentos = 6
letras_usadas = []

print("\n¡Comienza el juego!")
print(ahorcado_estados[6 - intentos]) # Muestra el estado inicial (6 intentos restantes)
print("  ".join(palabra_oculta))

# Juego
while intentos > 0 and "_" in palabra_oculta:
    letra = input("\nIngresa una letra:  ").lower()

    if letra in letras_usadas:
        print("Ya usaste esa letra.")
        continue

    letras_usadas.append(letra)

    if letra in palabra:
        print("¡Bien!")
        for i in range(len(palabra)):
            if palabra[i] == letra:
                palabra_oculta[i] = letra
    else:
        intentos -= 1
        print(f"Incorrecto. Te quedan {intentos} intentos.")

    print(ahorcado_estados[6 - intentos]) # Muestra el estado actual del ahorcado
    print("  ".join(palabra_oculta))
    print("Letras usadas: ", ", ".join(letras_usadas))

# Resultado final
if "_" not in palabra_oculta:
    print(ahorcado_estados[6 - intentos]) # Muestra el estado final al ganar
    print("\n ¡Ganaste! La palabra era: ", palabra)
else:
    print(ahorcado_estados[6 - intentos]) # Muestra el estado final al perder
    print("\n Perdiste. La palabra era: ", palabra)
