# Pedir al usuario que ingrese un texto
texto = input("Ingresa un texto: ").lower()

# Pedir al usuario que ingrese tres letras
letra1 = input("Ingresa la letra 1: ").lower()
letra2 = input("Ingresa la letra 2: ").lower()
letra3 = input("Ingresa la letra 3: ").lower()

# 1. Contar cuántas veces aparece cada una de las letras elegidas
print(f"La letra '{letra1}' aparece {texto.count(letra1)} veces en el texto.")
print(f"La letra '{letra2}' aparece {texto.count(letra2)} veces en el texto.")
print(f"La letra '{letra3}' aparece {texto.count(letra3)} veces en el texto.")

# 2. Contar cuántas palabras hay en el texto
palabras = texto.split()
print(f"El texto tiene {len(palabras)} palabras.")

# 3. Obtener la primera y la última letra del texto
primera_letra = texto[0] if len(texto) > 0 else ''
ultima_letra = texto[-1] if len(texto) > 0 else ''
print(f"La primera letra del texto es: '{primera_letra}'")
print(f"La última letra del texto es: '{ultima_letra}'")

# 4. Mostrar cómo quedaría el texto si invertimos el orden de las palabras
texto_invertido = ' '.join(palabras[::-1])
print(f"El texto con el orden de las palabras invertido es: \n{texto_invertido}")

# 5. Verificar si la palabra 'Python' está en el texto
print("La palabra 'Python' se encuentra en el texto." if 'python' in texto else "La palabra 'Python' NO se encuentra en el texto.")