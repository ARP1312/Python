a = open('my_first.txt',mode = 'r',encoding = 'UTF-8')


print(a)

if a:
    print('file opened')




 
one = a.name
print('file name is = ',one)


two = a.encoding
print('encoding = ',two)

three = a.mode
print('mode = ',three)

four = a.closed
print('is file closed? = ', four)


a.close()


five = a.closed
print('is file closed = ', five)




print('------------------------------')


b = open('my_first.txt',mode = 'w',buffering = -1)

six = b.mode
print('mode = ',six)


seven = b.encoding
print('encoding = ',seven)




