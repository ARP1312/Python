import os

a = os.path.isfile('my_first.txt')
print(a)


b = os.path.isfile('hello.txt')
print(b)


print('-------------------------------')


# how to avoid error message


if os.path.isfile('my_first.txt'):

    print('file is exist')

    o1 = open('my_first.txt',mode = 'r')

    print(o1.read())

else:
    print("File does't exist")

    

print('---------------------------------')




if os.path.isfile('hello.txt'):

    print('file is exist')

    o2 = open('hello.txt',mode = 'r')

    print(o2.read())

else:
    print("File does't exist")





print('---------------------------------')




filename = input('Enter the file name : ')

file = filename + ".txt"

if os.path.isfile(file):

    print('file is exist')

    o2 = open(file,mode = 'r')

    print(o2.read())

else:
    print("File does't exist")


    



