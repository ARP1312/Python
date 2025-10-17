class Student:
    collage_name = "XYZ collage"

    def a_division(self):
        print("this is A division")







c1 = Student()
c1.a_division()

print(c1.collage_name)
print(c1.a_division())


print("-----------------------------------------")


class Teachers:
    collage_name = "ABC collage"

    def __init__(self,name,salary):

        self.name = name
        self.salary = salary

    def first (self):
        print("teachers name = ",self.name)

    def second (self):
        return self.salary




t1 = Teachers("tony stark",1000000000)

t1.first()
print("salary pf teachers = ",t1.second())







print("-----------------------------------------------------")



class Students:

    def __init__(self, name,marks):
        self.name = name
        self.marks = marks



    def subs(self):

        sum = 0

        for value in self.marks:
            sum += value
        print(self.name ,"the avarage =  ",sum / 3)




t1 = Students("bruce wayne",[90,91,95])

t1.subs()



# change attribute value

t1.name = "john wick"
t1.subs()


print("---------------------------------------")

class Cars:
    @staticmethod     #decorator

    def brand():
        print("lamborghini")




c1 = Cars()

c1.brand()