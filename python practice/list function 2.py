# count()

a=[10,20,30,10,40,10,10,]


b=a.count(10)     # direct value assign
print(b)


c=10
d=a.count(c)     # assign in varible
print(d)


d = ["abhi","shubham","devansh"]

print(d.count("a"))




print("_________________________")
# max()



a1=[10,20,30,40]

b1= max(a1)
print(b1)


a2=["a","b","c","d"]
b2= max(a2)
print(b2)



a3=["a","b","d","D"]
b3=max(a3)
print(b3)



a4=["aa","ab","ac","ad"]
b4=max(a4)
print(b4)




a5=["hii","hello"]
b5=max(a5)
print(b5)

a6=["hei","hello"]
b6=max(a6)
print(b6)


a7=["z","yz"]
b7=max(a7)
print(b7)

a8=["z","ybhi"]
b8=max(a8)
print(b8)


a9 ="arp"
a10 = "abhi"

b9=max(a9,a10,key=len)
print(b9)


vl = "helloworld"

max_val = max(vl)
print(max_val)


print("____________________")


# min()


x1 = [10,20,30,40]

print(min(x1))




x2 = ["c","b","a","d"]

print(min(x2))


x3 = ["d","c","b","B"]

print(min(x3))

x4 = ["aa","ab","ac","ad"]

print(min(x4))


x5=["aA","ab","ac","aa"]

print(min(x5))


x6=["hii","hello"]

print(min(x6))



x7 = ["z","yb"]

print(min(x7))



x8 = {5:25 , 4:16 , -1 : 1, -2:4, 10:100}

print(min(x8))

x8_1 = min(x8, key = lambda k:x8[k])

print(x8[x8_1])



print("________________")
# sort

p1 = [10,20,30,50,10]
p1.sort()
print(p1)


p1 = [15,21,10,5,100]
p1.sort(reverse=True)
print(p1)


p2 = ["z","b","c","a"]
p2.sort()
print(p2)

p5 = ["Ford", "BMW", "Volvo"]
p5.sort()
print(p5)



p3 = ["c1","b1","d1","a1"]
p3.sort()
print(p3)

p4 = [5,7,9,2,4,1,0]

p4.sort()
print(p4)


name = ["abhi","shubham","devansh"]
name.sort()
print(name)




print("_______________________")


#  reverse

k1 = [10,20,30,40]

print(k1.reverse())




k2 = [50,60,70,80,50]

k2.reverse()

print(k2)



k3 = ["a","b","c","d"]

k3.reverse()

print(k3)


k4 = ["abhi","shubham","devansh"]

k4.reverse()

print(k4)



print("_________________")



# index


i1 = [10,20,30,40]

print(i1.index(20))



i2 = [50,60,70,80]
j2 = i2.index(80)
print(j2)



i3 = ["a","b","c","d"]

print(i3.index("c"))




list1 = [1, 2, 3, 4, 1, 1, 1, 4, 5]

print(list1.index(4,4,8))



