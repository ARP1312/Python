
#   write in existing file 

a = open('testing.txt',mode = 'w')
print(a)
b = a.write("This is my words")      # return no of chars available in file
print(b)
a.close()




#  over write content => ('hello this is testing')


c = open("testing2.txt",mode = 'w')

c.write("Hello\nMy favourite player is\nRonaldo")

c.close()






# multiple time 



d = open("testing3.txt",mode = 'w')

d.write("Hello\n")
d.write("my favourite movie is\n")
d.write("Avangers: End game")

d.close()





# file not exist


e = open("notExist1.txt",mode = 'w')

e.write("This worldcup is host by America, Canada, Mexico")

e.close()



#f = open("notExist1.txt",mode = 'w')

#f.write(12342345)

#f.close()




file = open("Employees.txt", "w")

for i in range(3):
   name = input("Enter the name of the employee: ")
   file.write(name)
   file.write("\n")
   
file.close()

print("Data is written into the file.")




