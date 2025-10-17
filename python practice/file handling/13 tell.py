a = open('my_first.txt','r')


print('pointer at beginning = ',a.tell())
a.read()
print('pointer at end = ',a.tell())


a.close()



print('-----------------------')



b = open('my_second.txt','r')



b.read(5)
print('pointer after read size = ',b.tell())


b.read(5)
print('pointer after 2nd read= ',b.tell())


b.read()
print('pointer at end = ',b.tell())

b.close() 
