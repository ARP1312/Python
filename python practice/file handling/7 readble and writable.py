a = open("my_first.txt",mode = 'r')

a1 = a.readable()
print(a1)


a2 =  a.writable()
print(a2)

a.close()


print('--------------------------------')

b = open("my_first.txt",mode = 'w')

b1 = b.readable()
print(b1)


b2 =  b.writable()
print(b2)

b.close()



print('--------------------------------')

c = open("my_first.txt",mode = 'w+')

c1 = c.readable()
print(c1)


c2 =  c.writable()
print(b2)

c.close()


