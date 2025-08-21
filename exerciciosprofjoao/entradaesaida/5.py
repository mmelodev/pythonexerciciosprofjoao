base = input("Digite a base do quadrado: ")
altura = input("Digite a altura do quadrado: ")

basetriangulo = input ("Digite a base do triângulo: ")
alturatriangulo = input("Digite a altura do triângulo: ")

basemaiortrapezio = input("Digite a base maior do trapézio: ")
basemenortrapezio = input("Digite a base menor do trapézio: ")
alturatrapezio = input("Digite a altura do trapézio: ")

areadoquadrado = float(base) * float(altura)
areadotriangulo = (float(basetriangulo) * float(alturatriangulo)) / 2
areadotrapezio = ((float(basemaiortrapezio) + float(basemenortrapezio)) * float(alturatrapezio)) / 2

print(f"A área do quadrado é: {areadoquadrado:.2f}")
print(f"A área do triângulo é: {areadotriangulo:.2f}")
print(f"A área do trapézio é: {areadotrapezio:.2f}")

if areadoquadrado > areadotriangulo and areadoquadrado > areadotrapezio:
    print("A área do quadrado é a maior.")
elif areadotriangulo > areadoquadrado and areadotriangulo > areadotrapezio:
    print("A área do triângulo é a maior.")
elif areadotrapezio > areadoquadrado and areadotrapezio > areadotriangulo:
    print("A área do trapézio é a maior.")