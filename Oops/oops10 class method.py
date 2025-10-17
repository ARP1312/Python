
class Person:

    name = "Anonymous"          # class attribute

    def changeName(self,name):
        self.name = name



p1 = Person()

p1.changeName("Tony stark")

print(p1.name)
print(Person.name)


print("-------------------------------")




# 1st way of change class attributes



class Person:

    name = "Hacker"          # class attribute

    def changeName(self,name):
        Person.name = name



p1 = Person()

p1.changeName("jack sparrow")

print(p1.name)
print(Person.name)




print("-------------------------")



# 2nd way

class Person3:

    name2 = "Anonymous"          # class attribute

    def changeName(self,name2):
        self.__class__.name2 = "john wick"



p2 = Person3()

p2.changeName("Tony stark")

print(p2.name2)
print(Person3.name2)




print("---------------------------------")




# 3rd way using @classmethod


class Person4:

    name4 = "Anonymous"          # class attribute

    @classmethod
    def changeName(xyz,n):
        xyz.name4 = n



p1 = Person4()

p1.changeName("lionel messi")

print(p1.name4)
print(Person4.name4)




