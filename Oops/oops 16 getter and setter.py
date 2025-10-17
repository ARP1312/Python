# without getter and setter


class Student:
    def __init__(self,name):
        self.name = name



s1 = Student("ronaldo")
print(s1.name)                   # direct access

s1.name = "messi"                # direct modification
print(s1.name)



print("-----------------------------")


class Students2:
    def __init__(self, age = 0):
        self._age = age

    #getter method
    def get_age(self):
        return self._age

    #setter method
    def set_age(self,x):
        self._age = x





s2 = Students2(41)

print(s2.get_age())        # retrive age

s2.set_age(50)             # set age
print(s2.get_age())

print(s2._age)







print("-------------------------")







class Students3:
    def __init__(self):
        self.__marks = ""

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):

        self.__marks = marks


s3 = Students3()

s3.set_marks("70%")                  # set marks

print(s3.get_marks())                # get marks



print("-----------------------------")


