
#  insert

a=[20,30,40,50]

a.insert(0,10)
print(a)

a.insert(2,20.5)
print(a)

a.insert(6,"Hii")
print(a)

a.insert(7,[1,2,3,4])
print(a)

a.insert(20,[5,6,7,8])
print(a)



b=len(a)


for c in range(b):
    print("this is loop",a[c])




print("_______________________")


# append ()

x=[2,3,4,5]


print(x)

x.append(10)
print(x)


x2=[20.1,20.2,20.3,20.4]

x.append(x2)
print(x)



print("___________________________")


# extend()



p=["a","b","c","d"]


print(p)


p.extend("e")
print(p)



q=["f","g","j","k"]     # list to list

p.extend(q)
print(p)



r = "helo"          #String to list

q.extend(r)
print(q)



s = ("a",20,True,False)  # tuple to list
t = [10,30,40,50]

t.extend(s)
print(t)


