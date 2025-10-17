import random
import hangman_stages


player_list = ["ronaldo","messi","neymar","beckham","yamal","pedri","carlos","maldini","ibrahimovic","maradona"]

chosen_player = random.choice(player_list)

print(chosen_player)

display = []

for i in range(len(chosen_player)):

    display += '_'

print(display)


lives = 6



game_over = False





while not game_over:

    guessed_letter = input("Guess a letter: ").lower()
    for position in range(len(chosen_player)):

        letter = chosen_player[position]

        if letter == guessed_letter:

            display[position] = guessed_letter
            print(display)



    if guessed_letter not in chosen_player:
        lives -= 1

        if lives == 0:
            game_over = True
            print("You Lose")


    if '_' not in display:
        game_over = True

    print(hangman_stages.stages[lives])



















