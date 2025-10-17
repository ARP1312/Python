a = open('my_first.txt',mode='r', buffering = 10, encoding = 'utf-8')

if a:
    print('file1 is opened')
    print(a)

print('----------------------------')


b = open('my_first.txt',mode='r', buffering = 1, encoding = 'utf-8')

if b:
    print('file2 is opened')
    print(b)



print('------------------------------')


c = open('my_first.txt',mode='r', buffering = -1, encoding = 'utf-8')

if c:
    print('file3 is opened')
    print(c)



print('------------------------------')



c = open('my_first.txt',mode='r', buffering = -1)

if c:
    print('file3 is opened')
    print(c)


print('-------------------------------')


d = open('my_first.txt',mode='r', buffering = 4096)

if d:
    print('file4 is opened')
    print(d)






