
# default constructor

class Student:
    name = "Neymar"
    def __init__(self):                          # init method with self parameter
        print(self)
        print("creating new student ")



s1 = Student()
print(s1.name)

print("---------------------------------------")


s2 = Student()
print(s2)


print("==========================================")


# parameterized constructors



class Car:
    carName = "contessa"
    print("program start")
    def __init__(self,company, price):
        self.company = company
        self.price = price
        print("adding the new car = ")




c1 = Car("defender", 10000000)
print(c1.company)
print(c1.price)

print("class attribute = ",Car.carName)



print("--------------------------------")


c2 = Car("ferrari",20000000)

print(c2.company)
print(c2.price)




print("-------------------------------")





class Sports:

    def __init__(self, sportsName, equipment):
        self.s = sportsName
        self.e = equipment




s1 = Sports("Football", "Ball")

print(s1.s)
print(s1.e)







print("==============================================")


class Phone:

    def __init__(self):
        print("Smartphones are define")


    def __init__(self,brand, name):
        self.brand = brand
        self.name = name



p1 = Phone("Apple","Iphone")
print(p1.brand)
print(p1.name)







print("------------------------------------------")



# preferance


class Players:
    name = "Ronaldo"              # class attribute

    def __init__(self,name,jersyNo):
        self.name = name
        self.no = jersyNo            # object attribute




p1 = Players("messi",10)
print(p1.name)
print(p1.no)


p2 = Players()
print(p2.name)