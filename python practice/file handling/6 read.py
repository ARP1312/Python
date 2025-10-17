a = open('my_first.txt',mode = 'r')

print(a)

data1 = a.read()
print(data1)

print('--------------------')



a.close()




b = open('my_first.txt',mode = 'r')

data2 = b.read(5)                          # size parameter
print(data2)


b.close()




print('---------------------')       


c = open('my_second.txt',mode = 'r')

data3 = c.read(15)                      # \n is a character , it is a line breaker

print(data3)

c.close()



print('----------------------------')


d = open('my_third.txt',mode = 'r')

data4 = d.read()
print(data4)

data5 = d.read(5)                     # file pointer issue = set at last i.e not return output
print(data5)


d.close()



print('----------------------------------')



e = open('my_fourth.txt',mode = 'r')

data6 = e.read(16)
print(data6)

data7 = e.read(5)                     # file pointer issue = set at 16 index no
print(data7)


e.close()






print('----------------------------------')



f = open('my_first.txt',mode = 'r')

data8 = f.read(-10)                   # size in negative
print(data8)



e.close()




