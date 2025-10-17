class Area:
    def find_area(self, x = None, y = None):

        if x!= None and y != None:
            print(x*y)

        elif x != None:
            print(x*x)

        else:
            print("nothing")



ob1 = Area()

ob1.find_area()
ob1.find_area(10)
ob1.find_area(10,2)



print("--------------------------")


class calculator:

    def addition(self, a = 1, b = 1, *args):

        result = a + b

        for num in args:
            result += num

            print(result)

        print(result)



a1 = calculator()

# using default argument
a1.addition()         # omit all
a1.addition(5)        # omit 2nd


# using multiple argument

a1.addition(1,2,)
a1.addition(1,2,10,20,30,40,50)

