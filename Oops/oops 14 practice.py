# q1
class Circle:
    def __init__(self, radius):
        self.radius = radius

    # calculate area =  pie r^2
    def area(self):
        return (22/7) * self.radius ** 2

    # circumference
    def perimeter(self):
        return 2 * (22/7) * self.radius




v1 = Circle(21)
print(v1.area())
print(v1.perimeter())


# Q2

print("---------------------------")



class Employee:
    def __init__(self, role, dept, salary):
        self.role = role
        self.dept = dept
        self.salary = salary


    def showdetails(self):
        print("role = ",self.role)
        print("dept = ", self.dept)
        print("dept = ",self.salary)
        print("-------------------------------")



class Engineer(Employee):

    def __init__(self, name, Id):

        self.name = name
        self.Id = Id
        print("Employee name = ",self.name, ", ID = ", self.Id)
        super().__init__("S/W Engineer","IT","90000")

engg1 = Engineer("tony stark",1234)
engg1.showdetails()

engg2 = Engineer("elon musk",1235)
engg2.showdetails()



print("================================")



class Order:
    def __init__(self, item, price):
        self.item = item
        self.price = price

    def __gt__(self, od2):
        return  self.price > od2.price






oder1 = Order("chips", 20)
oder2 = Order("tea", 10)

print(oder1 > oder2)