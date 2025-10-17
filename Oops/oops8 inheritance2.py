# multiple inheritance


class A:
    VarA = "welcome to class A"


class B:
    VarB = "welcome to class B"


class C(A,B):
    VarC = "Welcome to class C"



c1 = C()

print(c1.VarA)
print(c1.VarB)
print(c1.VarC)



print("----------------------------")



class Car:

    def companies(self,brand_name):
        self.brand_name = brand_name
        print(self.brand_name)


class Model:

     def models(self,mname):
         self.mname = mname
         print(self.mname)





class Price(Car,Model):

    def value (self,v1):
        self.value1 = v1
        print(self.value1)














cars =   Price()           # object creating

cars.value(50000000)

cars.models("defender")

cars.companies("Range Rover")


