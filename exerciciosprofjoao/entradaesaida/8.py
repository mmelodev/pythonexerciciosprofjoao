contanorestaurante = float(input("Digite o valor da conta do restaurante: "))
gorjeta = float(contanorestaurante) * 0.10
total = float(contanorestaurante) + gorjeta
print(f"Valor da conta: R$ {contanorestaurante:.2f}")
print(f"Valor da gorjeta: R$ {gorjeta:.2f}")
print(f"Valor total a pagar: R$ {total:.2f}")