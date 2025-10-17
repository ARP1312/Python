list2=[]

while True:
    myInput1=int(input('''
    1 = Push element
    2 = Pop first element
    3 = First element
    4 = Last element
    5 = Diplay element
    6 = Exit
    Enter any no to start operation =  '''))
    if myInput1==1:
                     newinput2 = input("Enter the values = ")
                     list2.append(newinput2)
                     print("defined values = ",list2)


    elif myInput1 == 2:
                      if len(list2) == 0:
                             print("queue is empty")

                      else:
                          del list2[0]
                          print(list2," item is deleted")
                       

    elif myInput1 == 3:
        if len(list2) == 0:
              print("queue is empty")
        else:
               print(list2[0]," = is first element")


    elif myInput1 == 4:
        if len(list2) == 0:
                 print("queue is empty")
        else:
                 print(list2[-1]," is last element")
 
    elif myInput1 == 5:
        if len(list2) == 0:
                 print("queue is empty")

        else:
                print(list2)


    elif myInput1 == 6:
            print("Now! queue is exit")
            break;

    else:
            print("Invalid operation")


        
                       
                   

                      
                 
 

