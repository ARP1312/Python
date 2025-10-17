per =eval(input("Enter the percentage = "))

if per >= 80 and per < 100 :
   print("first div")

elif per >= 60 and per < 80:
    print("second div")

elif per >= 35 and per < 60:
    print("Third div")

elif per > 100:
   print("Invalid percentage")

elif per < 0:
   print("Percentage can not show in Negative")
   
else :
    print("Fail")

