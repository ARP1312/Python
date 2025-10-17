# super() used in multiline inheritance


class Car:

    def __init__(self,type):
        self.type = type
        print("the type of car is = ", self.type)


    @staticmethod
    def start():
        print("the car is start")


    @staticmethod
    def accelate():
        print("accelate the engine")

    @staticmethod
    def stop():
        print("the car is stop")


class ToyatoCar(Car):

    def __init__(self,name,type,Type):
        super().__init__(type)
        self.type2 = Type
        self.name = name

        super().start()
        super().accelate()
        super().stop()






car1 = ToyatoCar("Fortuner","Petrol","Diesel")

print(car1.name)
print(car1.type2)





print("--------------------------")


class Phones:

    def phn(self,pname):
        self.pname = pname
        print("this is the phone = ",self.pname)




class Headphone:

    def hphn(self,hname):
        self.hname = hname
        print("this is headphone = ",self.hname)





class Console(Phones,Headphone):

    def gamingConsole(self,cname,pname,hname):
        self.cname = cname
        print("gaming console = ",self.cname)

        super().phn(pname)

        super().hphn(hname)





electronic = Console()

electronic.gamingConsole("Playstation","Iphone","Noise")


















