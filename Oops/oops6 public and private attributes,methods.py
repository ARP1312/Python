class Account:

    def __init__(self, acc_no, acc_pass):
        self.no = acc_no
        self.__password = acc_pass             # make attribute private using __(underscore) before attribute name
        print(self.__password)

    def reset_pass (self):
        return  self.__password



acc1 = Account(12345,"@ABcd")
print(acc1.no)
# print(acc1.__password)      got error


print("-------------------------")




acc2 = Account(10111213,"#qwertyu")

print(acc2.no)
acc2.reset_pass()
print("accesing through methods = ",acc2.reset_pass())       # we can access out of class scope using in methods





print("-----------------------------")

# private methods

class Person:

    def __hello(self):                            #  private methods
        print("hello world")


    def welcome(self):
        self.__hello()                            #  can access through another method and get result







p1 = Person()

p1.welcome()

# p1.__hello()         cant access



print("------------------------------")


class Students2:

    def __init__(self,name):
        self.name1 = name
        print(self.name1)
        self.__age()             # access method in another method



    def __age (self):        # private method
        print(30)





s3 = Students2("beckham")

#     s3.__age()        cant access