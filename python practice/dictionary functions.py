d={

 'name': 'abhi',
 'fees':5000,
 'course':'python'
}


# direct
print(d['name'])


print("___________________")

# .get()
q1 = d.get("fees")
q2 = d.get('course')


print(q1)
print(q2)
print(d.get("name"))


print("______________________")

#.keys()

q3 = d.keys()
print(q3)        #dict keys 

print(d.keys())


# using for loop
for q4 in d.keys():
    print(q4)

print("_______________________")



# .values()

q5 = d.values()
print(q5)       #dict values

print(d.values())


for q6 in d.values():
    print(q6)

print("_________________________")


# .items


q7 = d.items()
print(q7)      # dict items


print(d.items())

for q8,q9 in d.items():
    print(q8,q9)
 
