class car:                              # class keyword and class name
    carname = "defender"                # class attribute

    def __init__(self,m,p):             # method 
        
        self.model = m                  # instance attribute                 
        self.price = p                  





land_rover = car("90v8",10000000)        # creat object
land_rover2 = car("discovery", 5000000)



print(car.carname)                       # access the class attribute using carname

print(land_rover.carname)                # access the car attribute using object
print(land_rover.model)                  
print(land_rover.price)                  # access the car attribute using instance attribute



print(land_rover2.model)
print(land_rover2.price)

# modify the instance varible



land_rover.model = "130v8"

print(land_rover.model)



# update class attribute using classname


car.carname = "Rolls Royce"

print(land_rover.carname)
print(land_rover2.carname)



# update class attribute using object 

land_rover.carname = "ferrari"

print(car.carname)
print(land_rover.carname)

