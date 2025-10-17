import random


l = ["Rock","Scissor","Paper"]


while True:
    ucount = 0
    ccount = 0

    userChoice = int(input('''
        Game Start...
        1 = press 1 if you want to start a game
        2 = press 2 if you want to Exit or dont want to play game

        => '''))

    if userChoice == 1:

        
        # 1st if range start===============================================================
        
            x = 1
            y = 1
            while True:
                
        # 1.1 if start----------------------------------------
                if (y < 7 and y >= 0):
                    y+=1
                    
                    
                else:
                    break

         # 1.1 if end----------------------------------------     
                
                for a in range(x,y,1):
                    
                    
                 # 1.2 if start/////////////////////////////////////////////////
                    if (y < 7 and y >= 0):
                        userInput = int(input('''
  
 Selact no according to following things 
   1 = Rock 
   2 = Scissor
   3 = Paper
    
=>'''))               # 1.2.1 if start_________________________________
                        if userInput == 1:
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
                        #1.2.1 if end_____________________________________
                                  
                
 

                    # 1.3 if start..................................................................................................................................................................................
                        if (userInput == 1) or (userInput == 2) or (userInput == 3):
                            computerChoice = random.choice(l)
                            if playerChoice == computerChoice:
                                print("User choice = ",playerChoice)
                                print("computer choice = ",computerChoice)
                                ucount += 1
                                ccount += 1
                            elif (playerChoice == "Rock" and computerChoice == "Scissor") or (playerChoice == "Scissor" and computerChoice == "Paper") or (playerChoice == "Paper" and computerChoice == "rock"):
                                
                                print("User choice = ",playerChoice)
                                print("computer choice = ",computerChoice)
                                ucount += 1
                            else:
                                print("User choice = ",playerChoice)
                                print("computer choice = ",computerChoice)
                                ccount += 1

                    # 1.3 if end.........................................................................................................
                            print("user count = ",ucount)
                            print("Computer count = ",ccount)
                            print("_________________________________________________ ")
                           
                           
                            
                        
                           
                        else:

                            break
                        # 1.2 if end ////////////////////////////////////////////////////////////////////////////////////////////





                    
                    # 1.4 if start
                    if (x < 7 and x >= 0):
                        x+=1
                        
                        
                    else:
                        break
            p = y
            

            if(p == 7):
                    if (ucount == ccount):
                        print("The match is Draw")
                    elif (ucount > ccount):
                        print("player won the match")
                    else:
                        print("Computer won the match")
            else:
                    print("please restart the game")

                 

   

    else:
        break
    # 1st if range end =============================================
