a = open('my_first.txt',mode = 'r')


if a:
    print('file is opened')

print(a)

b = a.close()



print(b)



if b:
    print('file is opened')

else:
    print('file is closed')
