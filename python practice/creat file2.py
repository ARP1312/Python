file1 = open("imp_file3.txt","w")

file1.write("hello world")

file1.close()




# now read


x = open("imp_file3.txt","r")

print(x.read())
