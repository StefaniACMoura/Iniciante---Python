print("Bem vindo ao meu primeiro Quiz!")
answer_user = input("Quer começar? (S/N)")

if answer_user != "S".lower():
    print("Ok, até mais!")
    exit()
elif answer_user == "S".lower():
    print("Ótimo! Vamos começar!")

score = 0


print("Pergunta 1: Em que país fica localizada a Amazonia?: \n A) Brasil \n B) Argentina \n C) Chile \n D) Peru")
answer_user = input("Resposta: ")

if answer_user == "A".lower():
    print("Parabéns! Você acertou!")
    score = score + 1
else: 
    print("Que pena! Você errou! A respsosta correta é A) Brasil.")

print("Pergunta 2: Qual valor da multiplicação de 5 por 5?: \n A) 10 \n B) 25 \n C) 50 \n D) 100")
answer_user = input("Resposta: ")

if answer_user == "B".lower():
    print("Parabéns! Você acertou!")
    score = score + 1
else: 
    print("Que pena! Você errou! A respsosta correta é B) 25.")

print("Pergunta 3: Se coelho é igual a 3, pato é igual a 2 e ornitorrinco é igual a 5, então cachorro é igual a?: \n A) 2 \n B) 7 \n C) 10 \n D) 3")
answer_user = input("Resposta: ")

if answer_user == "D".lower():
    print("Parabéns! Você acertou!")
    score = score + 1
else: 
    print("Que pena! Você errou! A respsosta correta é D) 3.")

print(f"Fim do Quiz! Sua pontuação final é: {score} de 3.")
