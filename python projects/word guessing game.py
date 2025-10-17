import random

football = ['ronaldo','messi','neymar','beckham','carlos','kaka','yamal']

cricket = ['dhoni','virat','yuvraj','gill','siraj','shami','kl']

actors = ['robert','tom','keanu','dwayne','murphy','jim','christian']



mens = football + cricket + actors

random_man = random.choice(mens)

print("Word Guessing Game")

print("The Game is start")

print("_______________________________________")


if random_man in football:
    print("Hint: the man is footballer")

elif random_man in cricket:
    print("Hint: the man is cricketer")

else:
    print("Hint: the man is actor")






user_input = ''
chances = 5


while chances > 0:

    wrong_input = 0

    for chars in random_man:

        if chars in user_input:

            print(chars, end = '')


        else:
            wrong_input +=1
            print(" _ ", end = '')


    

    if wrong_input == 0:
             print("\n Congratulations. You won the game, thw word is")

             break



    user = input("\n Enter the word => ")

    user_input += user


    if user not in random_man:

        chances -= 1
        print(f"Wrong word , you have {chances} chances remaining.")


    if chances == 0:

        print("You lose the game")
        


    
        


        


    
