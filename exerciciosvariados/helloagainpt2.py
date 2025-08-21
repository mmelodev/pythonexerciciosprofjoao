nome = (input('Olá! Qual é o seu nome? '))

idade = int(input('Qual é a sua idade, desculpa perguntar? '))

if idade <= 0:
    print('Desculpa, ' +nome+ ". A idade que você colocou está inválida! Como alguém pode ter " + str(idade) + " anos?")
elif idade >= 130:
    print('Sério?, ' + nome + ', ' +str(idade)+ ' anos, essa idade? Não sei como é possível, mas okay')
elif idade <= 30:
    print('Que massa, ' + nome + ', você querer entrar na programação e ainda sendo tão novo! Apenas ' +str(idade) +' anos!')
elif idade > 30 and idade <= 50:
    print('Que legal! ' + nome + '. É uma ótima idade para aprender programação e aumentar suas oportunidades! Não se ache velho, pois com ' +str(idade)+ ' anos você nem está na metade da vida ainda!')
else:
    print ('Incrível você querer entrar na programção com ' +str(idade)+ ' anos! ' +nome+ '. É realmente uma área que não tem idade!')


#[NOVO PROBLEMA] idade = int(input('Qual é a sua idade,', +nome+ ', desculpa perguntar? ')) -> Como eu faço essa linha trazer o nome que coloquei no input anterior?
#Era só colocar o str(idade) e depois "somar" com as strings
#[CORRGIDO]Meu problema agora é saber como juntar um número com uma string no mesmo print("")