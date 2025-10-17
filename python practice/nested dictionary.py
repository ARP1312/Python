data1={

'name':{'fname':'abhi','mname':'ravindra','lname':'pawar'},
'course1':{'cname1':'python','duration1':'6months','fees1':2000},
'course2':{'cname2':'java','duration2':'8months','fees2':3000},
'course3':{'cname3':'android','duration3':'10months','fees3':4000},
'course4':{'cname4':'cloud','duration4':'12months','fees4':5000},

    }

print(data1)

print("____________________________________")

print(data1 ['name'])
print(data1 ['course1'])
print(data1 ['course2'])
print(data1 ['course3'])
print(data1 ['course4'])

print("-------------------------------------")


print(data1 ['name'] ['fname'])
print(data1 ['course1'] ['cname1'])
print(data1 ['course2'] ['cname2'])
print(data1 ['course3'] ['cname3'])
print(data1 ['course4'] ['cname4'])



print("_____________________________________")


print(data1 ['name'] ['fname']," = ",data1 ['name'] ['mname']," = ",data1 ['name'] ['lname'])
print(data1 ['course1'] ['cname1']," = ",data1 ['course1'] ['duration1']," = ",data1 ['course1'] ['fees1'])
print(data1 ['course2'] ['cname2']," = ",data1 ['course2'] ['duration2']," = ",data1 ['course2'] ['fees2'])
print(data1 ['course3'] ['cname3']," = ",data1 ['course3'] ['duration3']," = ",data1 ['course3'] ['fees3'])
print(data1 ['course4'] ['cname4']," = ",data1 ['course4'] ['duration4']," = ",data1 ['course4'] ['fees4'])




print(",,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,")


for k,v in data1.items():
    print(k,v)


