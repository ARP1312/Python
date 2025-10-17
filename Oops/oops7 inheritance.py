class Car:
    color = "White"

    @staticmethod
    def start():
        print("car start")


    @staticmethod
    def stop():
        print("car stopped")


    def run(self,color):
        self.color = color
        print(self.color)




class Toyota(Car):

    def __init__(self,name):
        self.name = name





car1 = Toyota("fortuner")
print(car1.name)

car1.start()
car1.stop()
car1.run("Black")


print("----------------------")

car2 = Toyota("land cruiser")

print(car2.name)
car2.start()
car2.stop()
print(car2.color)





print("===============================================")



# multi-level inheritance

class Club:

    club_name = "Barcelona"

    @staticmethod
    def country():
        print("This club is belongs from spain country")

    @staticmethod
    def trophies():
        print("this club have 5 trophies")


    def sponsor(self,company):
        self.cname = company
        print(self.cname)




class Players(Club):

    def __init__(self,name,no):
        self.playerName = name
        self.jersy_no = no



class Position(Players):

    def __init__(self,position_side):
        self.side = position_side








p1 = Position("CF")
print(p1.side)



p1 = Players("Messi",10)


print(p1.playerName)
print(p1.jersy_no)


p1.country()
p1.trophies()
p1.sponsor("Adidas")






print("---------------------------------")


p2 = Position("CF")

print(p2.side)


p1.country()
p1.trophies()
p1.sponsor("PUMA")


p2 = Players("Neymar",11)


print(p2.playerName)
print(p2.jersy_no)

p2.country()
p2.trophies()
p2.sponsor("Nike")




print(p2.playerName,p2.jersy_no)
print(p2.side)