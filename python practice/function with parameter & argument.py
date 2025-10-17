def myFunction(no1,no2):
    print(no1 + no2)




myFunction(10,20)




no1 = 30
no2 = 40
myFunction(no1,no2)



a = 50
b = 60
myFunction(a,b)





print("______________________")


#  set default value




def add(a = 10,b = 5):             # all non default argument
    print(a+b)


add(5)    






def newFunction(v1, v2 = 5):       # default argument after non default argument
    print(v1+v2)


newFunction(10)
newFunction(10,10)







# 2nd calling a function  without  keyword argument


def student(firstName,lastName = "pawar" , percentage = 80 , current_year = "first-year"):
    print(firstName , lastName , " got ",percentage," in ",current_year)


student("abhi")

student("prajwal","nikam")

student("anant","pol",70)

student("prashant","bachhe",60,"last-year")

student("dolly",70,"second-year","gates")



print("______________________________________")





# 3rd calling function with calling a argument

def sdata(fname, lname , hobby = "football", age = 10):
    print(fname , lname , hobby , age)



sdata(fname = "abhi", lname = "pawar")

sdata(fname = "shubham", lname = "powar",hobby = "cricket" )

sdata(fname = "micheal", lname = "phelps",hobby = "swimming" , age = 40)

sdata("chris", lname = "hemsworth" , hobby = "actor" , age = 50)









# error def player(name, sport = "football" , jersey_no):
          









    
    
