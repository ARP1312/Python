list1=[]

while True:
    userinput1=int(input('''

              1 Push elements
              2 Pop elements
              3 Peek element
              4 Display  elements
              5 Exit
choose operation no wise = '''))

    if userinput1==1:
            userinput2 = input("Enter the values = ")
            list1.append(userinput2)
            print(list1)



    elif userinput1==2:
        
        if  len(list1)==0:
             print("stack is empty")
        else:
              del_item = list1.pop()
              print(del_item," is deleted")
              print("remaining item is = ",list1)



    elif userinput1==3:
          if len(list1) == 0:
              print("stack is empty")
          else:
              print("last element from stack = ",list1[-1])   # peek element


    elif userinput1==4:
            print("Dis1play last element = ",list1)



    elif userinput1==5:
            print("Now! program is exit")
            break;

    else:
            print("Invalid operation")

        
        

    
