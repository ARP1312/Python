a = open("testing4.txt", mode = 'w')

list1 = ["Ronaldo messi beckham neymar zltan"]

a1 = a.writelines(list1)

print(a1)
a.close()


b = open("testing5.txt", mode = 'w')

list2 = ["defender","lamborghini","supra","ferrari"]

b1 = b.writelines(list2)

print(b1)
b.close()


# file not exist



c = open("testing6.txt", mode = 'w')

list3 = ["Tom\n","jonny\n","dwayne\n","keanu"]

c1 = c.writelines(list3)

print(c1)
c.close()


d = open("testing7.txt", mode = 'w')

list4 = ["cricket\n football\n hockey\n badminton"]

d1 = d.writelines(list4)

print(d1)
d.close()



# using tuple





e = open("testing8.txt", mode = 'w')

list5 = ("apple\n", "google\n", "microsoft\n", "nvidia")

e1 = e.writelines(list5)

print(e1)
e.close()


# using set


f = open("testing9.txt", mode = 'w')

list6 = {"sachin","virat","shikhar","dhoni"}

f1 = f.writelines(list6)

print(f1)
f.close()






file1 = open("Employees2.txt", "w")
lst = []
for i in range(3):
    name = input("Enter the name of the employee: ")
    lst.append(name + '\n')
    
file1.writelines(lst)
file1.close()
print("Data is written into the file.")



