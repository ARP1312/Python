# 1] close() = python not take gurantee in the case of excepetion 


a = open('my_first.txt',mode = 'r')

if a:
    print('file open')


b = a.close()

if b:
    print('file not close')

else:
    print('file closed')
    




print('----------------------------')



try:
    c = open('hello.txt',mode = 'r')

    if c:
        print('file is opened')

finally:
    
    d = c.close() 
    if d:
        print('file is closed')

    
        

    
