a = open('first.txt',mode = 'r')
b = open('second.txt',mode = 'w')

data  = a.readlines()


for line in data:    
    b.write(line)


a.close()
b.close()







c = open('first.txt',mode = 'r')
d = open('third.txt',mode = 'w')



for line2 in c:    
    d.write(line2)


c.close()
d.close()
