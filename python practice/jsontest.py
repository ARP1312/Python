import json


countries = {"c1":"india",
             "c2":"uk",
             "c3":"america",
             "c4":"Russia",
             "c5":False
             }


print(type(countries ))



f = json.dumps(countries)


print(f,type(f))






print("_________________________________________________________________________")




names = '{"n1":"Tom", "n2":"john", "n3":"Ethan", "n4":"Tony"}'

print(names,type(names))

a = json.loads(names)

print(a)


print(a["n1"])


