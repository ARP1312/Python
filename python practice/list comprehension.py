a=[b for b in range(1,51)]

print(a)

print("_____________________________")


c=[d for d in range(1,101) if d%2==0]

print(c)


print("_______________________________")


# string comprehence in list


z="abhi"
x=[y for y in z]

print(x)




p="hello mello fello gello pello"

q=[r for r in p if "l" not in r]

print(q)




k="hello mello fello gello pello"

l=[m for m in k if "l" in m]

print(l)









a1 ="hii"

b1="fep"

c1="bcz"


abc1=a1,b1,c1

print(type(abc1))


new=[one for one in abc1]

print(new)


 
no1=(0,0,0,1,1,1,2,2,2)
no2=(0,1,2)


for z1 in range(0,3):
    print(abc1[no1[z1]] [no2[z1]])





print("_______________________________________")


mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
res = [row for row in mat]
print(res)



mat2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
res2 = [val2 for row2 in mat2 for val2 in row2]
print(res2)







