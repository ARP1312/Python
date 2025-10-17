import json

file1 = open("myJson.json","r")


print(type(file1))

x = file1.read()

print(type(x))

final = json.loads(x)


print(final)
print(type(final))


print("_______________________________________________________")


for b in final:
    print(b+" = ",final[b])

