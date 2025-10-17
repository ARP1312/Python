import json


d = '{"cname":"python","fees":10000,"duration":"6-months"}'

print(d)
print(type(d))


x = json.loads(d)


print(x)
print(type(x))


for a in x:
    print(x[a])



    




