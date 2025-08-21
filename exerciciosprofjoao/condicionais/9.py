valor1 = input("Digite o primeiro valor: ")
valor2 = input("Digite o segundo valor: ")
valor3 = input("Digite o terceiro valor: ")
if float(valor1) > float(valor2) and float(valor1) > float(valor3):
    print(f"O maior valor é: {valor1}")
elif float(valor2) > float(valor1) and float(valor2) > float(valor3):
    print(f"O maior valor é: {valor2}")
else:
    print(f"O maior valor é: {valor3}")
    
    
    