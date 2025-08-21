largura = input("Digite a largura do piscina: ")
comprimento = input("Digite o comprimento do piscina: ")
profundidade = input("Digite a profundidade da piscina: ")
volume = float(largura) * float(comprimento) * float(profundidade)
print(f"O volume da piscina é: {volume:.2f} m³")

bomba = 20000/60

tempo = volume / bomba
print(f"Tempo necessário para encher a piscina: {tempo:.2f} minutos")