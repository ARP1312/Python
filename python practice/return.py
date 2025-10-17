
def nos(n1,n2):
     n =  n1+ n2      # without return statement



print(nos(10,20))



print("_____________________________")


def add(a = 10,b = 10):
    c = a + b
    return c

new = add(30,40)
print(new)


new2 = add(20)
print(new2)





print("__________________")



def multiply(v1,v2):
    return v1 * v2, v1 * v1



s = multiply(15,7) 
print(s, type(s))



print("_____________________")


def test(v3,v4):
    return v3  + v4




t = test(25,25)
print(t)
print(t + 10)






print("_________________________")


def appendItems(item1, item2 = []):
    item2.append(item1)
    return item2




print(appendItems("mobile"))
print(appendItems("football"))
print(appendItems("books"),type(appendItems("bat")))







print("_________________________________")


def addToDictionary(thingName,thingQuantity, things = {}):
    things[thingName] = thingQuantity
    return things



print(addToDictionary("notebook",1))
print(addToDictionary(2,"ball"))





print("_____________________________________")


# using none as a default argument

def usingNone(itemName, itemList = None):
     if itemList == None :
          itemList = []
          itemList.append(itemName)
          return itemList


print(usingNone("facebook"))

print(usingNone("Instagram"))

print(usingNone("whatsapp","snapchat"))




print("__________________________________________")



def useNone2(item1,itemall = None):
     if itemall == None:
          itemall = []
          itemall.append(item1)
          return itemall
     else:
          itemall = []
          itemall.extend([item1,"not any"])
          return itemall


print(useNone2("ronaldo"))     

print(useNone2("messi","neymar"))







print("_______________________________________________")





def useNoneDictionary(dictName,dictQuantity, allDict= None):
     if allDict == None:
          allDict = {}
          allDict[dictName] = dictQuantity
          return allDict


print(useNoneDictionary("oxford",1))


print(useNoneDictionary("harvard",2,3))






print("_______________________________________________")

def useDictionary(dict1,dictValue,dictItems = None):
     if dictItems == None:
          dictItems = {}
          dictItems[dict1] = dictValue
          return dictItems

     else:
          dictItems = {}
          dictItems[dict1] = (dictValue,"not any")
          return dictItems



print(useDictionary("Iphone",100000))

print(useDictionary("samsung",500000,10000))     

          
          







