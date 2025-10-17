a=[10,20,30,40,50,60]


b=len(a)




# using range


for c in range(b):
    print(a[c])

print("______________________")


# using for loop

for d in a:
    print(d)


print("________________________")

# reverse  using range (using positive decrement)


for e in range(b-1,-1,-1):
    print(a[e])


# reverse  using range function ( using negative increment)

print("__________________________")

for f in range(-1,-7,-1):
    print(a[f])
