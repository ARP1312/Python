import datetime

x = datetime.datetime.now()      # year , month , date , current-time 
print(x)




print(datetime.datetime(2040,3,1))       # year, month , date ,  12



print("_______________________________________________")
# stfrtime()


#b 
print(datetime.datetime.now().strftime("%b"))


#B
print(datetime.datetime.now().strftime("%B"))

#m
print(datetime.datetime.now().strftime("%m"))

#y
print(datetime.datetime.now().strftime("%y"))

#Y
print(datetime.datetime.now().strftime("%Y"))


#H
print(datetime.datetime.now().strftime("%H"))

#I
print(datetime.datetime.now().strftime("%I"))

#p
print(datetime.datetime.now().strftime("%p"))

#M
print(datetime.datetime.now().strftime("%M"))

#a
print(datetime.datetime.now().strftime("%a"))

#A
print(datetime.datetime.now().strftime("%A"))


#w    weekdy
print(datetime.datetime.now().strftime("%w"))


#d
print(datetime.datetime.now().strftime("%d"))

#s
print(datetime.datetime.now().strftime("%S"))


#f
print(datetime.datetime.now().strftime("%f"))


#z
print(datetime.datetime.now().strftime("%z"))

#Z
print(datetime.datetime.now().strftime("%Z"))



#j
print(datetime.datetime.now().strftime("%j"))

#u
print(datetime.datetime.now().strftime("%U"))

#W
print(datetime.datetime.now().strftime("%W"))







# print(datetime.datetime.now().strftime("%Y","b","I","M"))       error(get only one argument)

print(datetime.datetime.now().strftime("%Y"),datetime.datetime.now().strftime("%b"),datetime.datetime.now().strftime("%I"),datetime.datetime.now().strftime("%p"))








