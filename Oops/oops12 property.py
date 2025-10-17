# problem

class Student:
    def __init__(self,phy,chem,math):

        self.phy = phy
        self.chem = chem
        self.math = math

        self.percentage = str((self.phy + self.chem + self.math) / 3)  + "%"




s1 = Student(90,91,92)

print("physics = ",s1.phy)
print("chemistry = ",s1.chem)
print("maths = ",s1.math)

print(s1.percentage)




# now change the marks of subjects


s1.phy = 80
print("change marks = ",s1.phy)


# still not change percentage
print(s1.percentage)



print("-----------------------------------")


#soution

# 1st way to change the update  create new method


class Student2:
    def __init__(self,phy,chem,math):

        self.phy = phy
        self.chem = chem
        self.math = math

        self.percentage = str((self.phy + self.chem + self.math) / 3)  + "%"

    def calculate_percentage(self):
        self.percentage = str((self.phy + self.chem + self.math) / 3) + "%"





s2 = Student2(90,91,92)

s2.chem = 80
s2.calculate_percentage()
print(s2.percentage)






print("--------------------------------------------")



class Student3:
    def __init__(self,phy,chem,math):

        self.phy = phy
        self.chem = chem
        self.math = math



    @property
    def calculate_percentage(self):                                 # turn method into getter
        return str((self.phy + self.chem + self.math) / 3) + "%"







s3 = Student3(90,91,92)

print("before change = ", s3.calculate_percentage)

# change marks
s3.math = 80
s3.phy = 85
s3.chem = 80

print("After change = ",s3.calculate_percentage)



print("========================================================")




class Person:

    def __init__(self,name):
        self.name = name

    @property
    def new_name(self):                             # this is getter
        print("getting name")
        return  self.name



per1 = Person("John cena")
print(per1.new_name)


per2 = Person("Undertaker")
print(per2.new_name)


# change value

per1.name = "Khali"
print(per1.new_name)