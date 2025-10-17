

#userinput = input("Enter the input = ")
#print(userinput)

#convert = userinput.split()
#print(convert)



# default parameter

text1 = "hello world , welcome"
msg1 = text1.split()
print(msg1)


# using ,

text2 = "hello,world,welcome"
msg2 = text2.split(',')
print(msg2)

# using :

text3 = "hello,:     world,,,, :welcome"
msg3 = text3.split(':')
print(msg3)

# using t

text4 = "catbatmatpatsat"
msg4 = text4.split('t')
print(msg4)

print('--------------------------------------')
# use 2nd parameter

text5 = "abiogenist.abirritant.abridgment.absolutist.abstergent.accelerant.accountant.accrescent"
msg5 = text5.split(".",0)
print(msg5)


text6 = "Banana, Apple, Strawberry, Avocado, Pineapple, Watermelon, Mango, Kiwi, Orange, Berry, Blueberry"
msg6 = text6.split(",",5)
print(msg6)



text7 = "Chevrolet Silverado....Ford F-Series....Toyota RAV4....Honda CR-V....GMC Sierra....Toyota Tacoma....Tesla Model Y"
msg7 = text7.split(".")
print(msg7)


text8 = "Allen Solly.Levi's.Peter England.Raymond.Fabindia.Louis Philippe.Van Heusen.Flying Machine."
msg8 = text8.split(".",2)
print(msg8)

text9 = "b,c,d,e,f,g,h,i,j,k,l"
msg9 = text9.split(",",-2)
print(msg9)

text10 = "b1,c1,d1,e1"
msg10 = text10.split(",",4)
print(msg10)

text10 = "b1,c1,d1,e1"
msg10 = text10.split(",",5)
print(msg10)
