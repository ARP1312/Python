class no:
    a = 10
    def myNo(self):
        print(self)
        print(self.a)

        self.b = self.a + self.a
        print(self.b)




number1 = no()           

number1.myNo()





# pass argument
print("___________________________________________")





class intNo:
    

    b = 10

    def newNo(self, arg1, arg2):
        print(arg1 + arg2)         
        
        self.x = arg1               #instance attribute
        self.y = arg2
        
        print(self.x)
        print(self.y)
        print(self.x * self.y)




test1 = intNo()

test1.newNo(10,20)

print("----------------------------------------------")

test2 = intNo()
test2.newNo(5,5)






