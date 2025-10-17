a = open('my_first.txt','r')

data1 = a.readlines()
print(data1)
print('0 => ',data1[0])

a.close()



print('--------------------')



b = open('my_second.txt','r')

data2 = b.readlines()
print(data2)


for c in data2:
    print(c,end = '')


b.close()





