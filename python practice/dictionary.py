
a = {

"name" : "Superman",
"age" : 40,
"powers" :"flying",
"planet" : "krypton" 
}


print(a)

print(a["name"])
print(a["age"])
print(a["powers"])
print(a["planet"])



for b in a:
    print(a[b])







uname = input("Enter the name :- ")
ucountry = input("Enter the country :- ")
uage=int(input("Enter the Age :- "))


udata=dict(name = uname, country = ucountry, age = uage)


print(udata,type(udata))

 




for getdata in udata:
    print(getdata ," = ",udata[getdata])
