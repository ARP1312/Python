class car:

    def __init__(self):
        self.clutch = False
        self.accelertor = False
        self.brek = False


    def start(self):
        self.clutch = True
        self.accelertor = True

        print("car is started.....")





car_condition = car()

car_condition.start()

