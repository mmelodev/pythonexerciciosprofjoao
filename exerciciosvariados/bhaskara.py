# Aqui voiu fazer um código para calcular a formula de baskhara

valora = float(input("Qual o valor de a? "))
valorb = float(input("Qual o valor de b? "))
valorc = float(input("Qual o valor de c? "))

#PIMEIRO PRECISAMOS ENCONTRAR O DELTA

print("#####")

print("Perfeito, sua equação é " + str(valorb) + "^2 - 4 * " + str(valora) + " * " + str(valorc))

print("#####")

valordelta = valorb**2-4*valora*valorc


if(valordelta < 0):
    print("Desculpe, mas o delta não pode ser negativo")
    print("#####")

elif (valordelta == 0):
    print("Desculpe, mas o delta não pode ser igual a zero")
    print("#####")

else:
    print("O valor do Delta é: " + str(valordelta))
    print("#####")
    
    #HORA DO RESTANTE DO BHASKARA
    
    valorx1 = -valorb + valordelta / 2*valora
    valorx2 = -valorb - valordelta / 2*valora
    
    print("O valor de X1 é: " + str(valorx1))
    print("O valor de X2 é: " + str(valorx2))
    print("##### FIM DO CÓDIGO #####")




