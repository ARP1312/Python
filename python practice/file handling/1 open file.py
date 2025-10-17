a = open('my_first.txt')

if a:
    print('File succesfull open')

print(type(a))




print('-------------------------')


b = open('D:/python practical/my_file2.txt',mode = 'r')       # key-value argument

if b:
    print('File succesfully open')




print('----------------------------')



c = open('D:/python practical/my_file2.txt','r')           # positional argument 


if c:
    print('succesfully open')
    print('file pointer => ',c)

    
