import random

user_points = 0                         

computer_points = 0 #Pontuação do computador

options = ['r', 'p', 't', 'l', 's'] #Lista de opções  

while True: #Condição 
    user_choice = input("Escolha R(Pedra)/P(Papel)/T(Tesoura)L(Lagarto)/S(Spock) ou Q para sair.").lower()
  # combo de funções. O lower vai executar tudo o que está antes dele. o lower faz com que todo carcatere seja transformado em minusculo (se digitado maiusculo)

    if user_choice == 'q':
        break  # break vai quebrar a repetição

    computer_choice = random.randint(0,4)
  #Escolha aleatória do computador 0:R. 1:P, 2:T, 3:L, 4:S

computer_option = options[computer_choice] #Escolha do computador

print("O computador escolheu: " + computer_option)

if user_choice  == computer_option:
        print("Empate!")
elif user_choice == 'r' and computer_option == 't':
        print("Você ganhou!")
        user_points += 1
elif user_choice == 'p' and computer_option == 'r':
        print("Você ganhou!")
        user_points += 1
elif user_choice == 's' and computer_option == 't':
        print("Você ganhou!")
        user_points += 1
elif user_choice == 'l' and computer_option == 'p':
        print("Você ganhou!")
        user_points += 1
elif user_choice == 't' and computer_option == 'l':
        print("Você ganhou!")
        user_points += 1
else:
        print("Você perdeu!")
        computer_points += 1
print("Sua pontuação:" + str(user_points))
print("Pontuação do computador:" + str(computer_points))

if computer_points > user_points:
    print("Derrota!!")
elif computer_points == user_points:
    print("Empate!!")
else:
    print("Vitória!!")


print("Goodbye!")