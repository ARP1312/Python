class cars:

    def __init__(self,name,price,model):

        self.name = name
        self.price = price
        self.model = model

        
    @staticmethod                           
    def test_data():
        print("is good car")


    def read_data(self):

        print("my favourite car is = ",self.name,"whose price is = ",self.price)
        print("whose model = ",self.model)

    @staticmethod
    def new_data():
        print("hello , this is test drive")










cars_data = cars("defender",10000000,130)


cars_data.read_data()

cars_data.test_data()

cars_data.new_data()
        
