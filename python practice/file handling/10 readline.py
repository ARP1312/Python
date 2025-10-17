a = open('my_second.txt',mode = 'r')

data1 = a.readline()
data2 = a.readline()

print(data1)        # /n = new line , /n = empty line
print(data2)

a.close()


print('--------------------------')





b = open('my_second.txt',mode = 'r')

data3 = b.readline()
data4 = b.readline()

print(data3,end = '')        
print(data4)

b.close()



# size



print('--------------------------')


c = open('my_second.txt',mode = 'r')

data5 = c.readline(3)
data6 = c.readline()

print(data5)        
print(data6)

c.close()





print('--------------------------')


d = open('my_second.txt',mode = 'r')

data7 = d.readline(3)
data8 = d.readline(5)

print(data7)        
print(data8)

d.close()

