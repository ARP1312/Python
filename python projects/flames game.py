from itertools import count

name1 = "ram"
name2 = "janu"

nameList1 = list(name1.upper())
nameList2 = list(name2.upper())


for l in nameList1:
    print("Checking",l)
    if l in nameList2:
        print("Found ",l)

        idx = nameList1.index(l)
        nameList1[idx] = '_'

        idx = nameList2.index(l)
        nameList2[idx] = '_'

        print("Replaced ",l)

print(nameList1)
print(nameList2)

names = nameList1 + nameList2


count = 0

for l in names:

    if(l != '_' and l != ' '):
        count += 1

print(count)
print('??????')

f = list('FLAMES')
print(len(f),'===========')

index = 0

while len(f) > 1:
    for i in range(count):
        index += 1
        print(index,'i = ',i)

        if index > len(f):
            print('hello world')
            index = 1
    print('----------',index)
    print(f[index - 1])
    f.remove(f[index - 1])
    index -= 1
    print('index = ',index, '& ',f)
    print('********* program start again **************')


print(f)



