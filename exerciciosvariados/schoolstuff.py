nome01 = ("Marcelo")
nome02 = ("Roberto")
nome03 = ("André")
nome04 = ("Antonio") 

seunome = input("Qual é o seu nome?")
idade = int(input("Opa "+seunome +", Qual sua idade?"))
perguntaprof = input("Você estudou no Estratégia?")
perguntaprof2 = input("Então, conhece algum dos professores de TI, certo?")
perguntaprof3 = input ("Perfeito, então me diga o nome de algum deles.")

if perguntaprof == ("Sim") or ("sim") or ("s") or ("yes"):{
    print(perguntaprof2)
} 
elif perguntaprof2 == ("Sim") or ("sim") or ("s") or ("yes"):{
    print(perguntaprof3)
}
elif perguntaprof3 == (nome01) or (nome02) or (nome03) or (nome04):{
    print("Parabéns, pode acessar o curso")    
} 
else:{
    print("Okay, então pode ir embora.")
} 

#Eu acredito que preciso colocar condicional dentro de condicional, tipo efeito cascata, mas n sei como fazer ainda   
#Esse código ta algum erro nas condicionais com o que eu to tentando fazer, to com preguiça de entender o que é agora 