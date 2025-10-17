class students:
    def __init__(self,name,marks):        # init method
        self.name = name
        self.marks = marks

    def avg_marks (self):

        sum = 0

        for total in self.marks:

            sum += total

        print("hi",self.name,"your avarage = ", sum/3)




        






sdata = students("tony stark",[99,98,97])

sdata.avg_marks()



# change name


sdata.name = "iron man"

sdata.avg_marks()

sdata.hello()




        

    
