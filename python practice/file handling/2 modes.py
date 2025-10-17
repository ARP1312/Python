a = open('my_first.txt',mode='r')
data1 = a.read()
print(data1)
a.close()


b = open('my_first.txt',mode = 'rb')
data2 = b.read()
print('binary mode = ',data2)
b.close()
