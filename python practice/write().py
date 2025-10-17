#creat the file

#x = open("imp_file2.txt","x")






# write in file

file1 = open("imp_file2.txt","w")

file1.write("python is very imp language")

file1.close()




# read the file

readFile = open("imp_file2.txt","r")

print(readFile.read())



# appending the file


readFile1 = open("imp_file2.txt","a")

readFile1.write("   ...switzerland is my favourite country")

readFile1.close()



y = open("imp_file2.txt","r")

print(y.read())



