student = ["abhi","shubham","devansh","vedanti","gouri"]

rollno = [1,2,3,4,5]

for stdata in zip(student,rollno):
    print(stdata)






no = [1,2,3,4,5]

square = [1,4,9,16,25]

for sqdata in zip(no,square):
    print(sqdata)



# zip used in dictionary comprehension

stock =["reliance","tata","HDFC"]
price=[2988,1000,1608]

new = {share:prices for share,prices in zip(stock,price)}

print(new,type(new))



# without zip 

x = [10,20,30,40]

y = [100,200,300,400]

for p in range(4):
    print(x[p],y[p])
