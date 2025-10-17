a = open('my_first.txt','r')


print('pointer at beginning = ',a.tell())
a.read()
print('pointer at end = ',a.tell())

a.seek(0)
print('after use seek = ',a.tell())

a.close()






print('-----------------------')


b = open('my_first.txt','r')

print('pointer at beginning = ',b.tell())
b.read(5)
print('pointer at end = ',b.tell())

b.seek(10)
print('after use seek = ',b.tell())

b.close()
