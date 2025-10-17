print(10 + 20)                # add
print("hello" + "world")      # concat
print([1,2,3] + [4,5,6])      # merge



class complex:
    def __init__(self,real, img):
        self.real = real
        self.img = img

    def showNo(self):
        print(self.real,"i + ",self.img,"j")

    def additions(self, num2):
        newReal = self.real + num2.real
        newImg  = self.img + num2.img

        print(self.real,"+",num2.real)
        print(self.img, "+",num2.img)

        return  complex(newReal , newImg)


c1 = complex(1,2)
c1.showNo()

c2 = complex(5,10)
c2.showNo()

print("--------------------")

c3 = c1.additions(c2)
c3.showNo()




print("=======================================")


#  using __add__

class complexNo2:
    def __init__(self, real,img):
        self.real = real
        self.img = img


    def displayNo(self):
        print(self.real ,"p +",self.img,"q")


    def __add__(self,num2):
        new1 =  self.real + num2.real
        new2 =  self.img + num2.img

        return complexNo2(new1, new2)








com1 = complexNo2(10,20)
com1.displayNo()


com2 = complexNo2(5,15)
com2.displayNo()


com3 = com1 + com2
com3.displayNo()



print("******************************************")


class complexNo3:
    def __init__(self, real,img):
        self.real = real
        self.img = img


    def visualNo(self):
        print(self.real ,"p -",self.img,"q")


    def __sub__(self,num2):
        new1 =  self.real - num2.real
        new2 =  self.img - num2.img

        return complexNo3(new1, new2)








coms1 = complexNo3(10,20)
coms1.visualNo()


coms2 = complexNo3(5,15)
coms2.visualNo()


coms3 = coms1 - coms2
coms3.visualNo()



print("===================================")






class complexNo4:
    def __init__(self, real,img):
        self.real = real
        self.img = img


    def seeNo(self):
        print(self.real ,"A *",self.img,"B")


    def __mul__(self,num2):
        new1 =  self.real * num2.real
        new2 =  self.img * num2.img

        return complexNo4(new1, new2)








cs1 = complexNo4(10,20)
cs1.seeNo()


cs2 = complexNo4(5,4)
cs2.seeNo()


cs3 = cs1 * cs2
cs3.seeNo()
