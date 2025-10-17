d={

  "name":"abhi",
  "fees":10000,
  "course":"java"

    }


#del

del d["fees"]
print(d.get("fees"))

print(d)


print("________________")



#pop()

c = d.pop("course")

print(c)
print(d)




print("____________________")


# dict()


p = dict(place = "italy", charges = 100000)
print(p)

v1 = "terminator"
v2 = "PVR"         


q = dict(movie = v1,theater = v2)            # assign value in varible
print(q)

print("__________________")


# update()


d.update({'fees':5000})
print(d)



# clear()

d.clear()
print(d)

