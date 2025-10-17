class Student:
    name = "Ronaldo"      #  class attributes
    name2 = "messi"



o1 = Student()
print(o1)                 # print memory address
print(o1.name)            # print name


o2 = Student()
print(o2)               # another memory address
print(o2.name2)         # print name2


print("-----------------------------------------")

class Car:
    brand = "Defender"
    price = 100000000
    print("hello world")



print("hiiiiiii")

c1 = Car()
print(c1)
print("car name = ",c1.brand)
print("car price = ",c1.price)



c2 = Car()
print(c2)

print("-------------------------------")
class Students:

    def __init__(self,name):
        self.nam = name
        print(self.nam)

    def name (self,name2):
        self.nam = name2
        print(self.nam)





s1 = Students("ABC")
print(s1.nam)
print(s1.nam)



s1.name("xyz")
print(s1.nam)
print(s1.nam)



print("----------")

print(s1.nam)
print(s1.nam)



