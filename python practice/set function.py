#set()

l =[1,2,3,4,5,6,7,8]

n = set(l)
print(n,type(n))


print("__________________________")

# remove()

a = {10,20,30,40,50,60,70,80}

b = a.remove(30)


print(a)
print(b)


print("____________________________")

# discard()


c = {1,2,3,4,5,6,7,8}

d = c.discard(3)

print(c)
print(d)



print("________________________________")
# pop


e = {1,2,3,4,5,6,7,8}

f = e.pop()
g = e.pop()

print(f,g)

print(e)


#clear()
print("______________________________")





h = {1,2,3,4,5,6,7,8}

i = h.clear()

print(i)

print(h)




print("_____________________________________")
#add()



j = {1,2,3,4,5,6,7,8}

k = j.add(9)

print(j)
print(k)



# update
print("_______________________________________")

m = [10,20,30,80,90,100]

n = {10,20,30,40,50}

p = {60,70}

o = n.update(m,p)


print(n,type(n))










