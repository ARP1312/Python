import random
l = ["Rock", "Scissor", "Paper"]

while True:
    ucount = 0
    ccount = 0

    userChoice = int(input('''
    
    1 = Press 1 if you want to start game
    2 = Press 2 if you want to exit or dont want to play game
    
    => 
    '''))


    if userChoice == 1:

        x = 1
        y = 1

        while True:

            # 1.2 if start===========================================================================================================================
            if (y < 7 and y >= 0):
                y+=1




            else:
                break

            for a in range(x,y,1):



                if (y < 7 and y >= 0):



                    userInput = int(input('''
                    Select no according to following thing

                       1 = Rock
                       2 = Scissor
                       3 = Paper

                     =>  '''))


                    # 1.2.1 if start__________________________________________________________________________________________________________________________________
                    if userInput == 1 :
                        playerChoice = "Rock"

                    elif userInput == 2:
                        playerChoice = "Scissor"

                    elif userInput == 3:
                        playerChoice = "Paper"

                    else:
                        print("Enter the valid no")

                        if True:
                            y-=2
                            x-=1
                            break


                    # 1.2.1 if end___________________________________________________________________________________________________________________________________


                    #1.3 if start .......................................................................................................................................

                    if (userInput == 1) or (userInput == 2) or (userInput == 3):

                        computerChoice = random.choice(l)

                        if playerChoice == computerChoice:
                            print("User choice = ", playerChoice)
                            print("Computer choice = ", computerChoice)
                            ucount += 1
                            ccount += 1


                        elif (playerChoice == "Rock" and computerChoice == "Scissor") or (playerChoice == "scissor" and computerChoice == "Paper") or (playerChoice == "Paper" and computerChoice == "Rock"):
                            print("User choice = ", playerChoice)
                            print("Computer choice = ", computerChoice)
                            ucount += 1

                        else:
                            print("User choice = ", playerChoice)
                            print("Computer choice = ", computerChoice)
                            ccount += 1

                        # 1.3 if end............................................................................................................................

                        print("User count = ",ucount)
                        print("Computer count = ",ccount)
                        print("____________________________________________________________")


                    else:
                        break

            # 1.4 if start
            if  (x < 7 and x >= 0):
                x+=1

            else:
                break


        p = y

        if (p == 7):

            if (ucount == ccount):
                print("the match is Draw")

            elif (ucount > ccount):
                print("Player won the match")

            else:
                print("Computer won the match")


        else:
            print("please restart the game")





    else:
        break

