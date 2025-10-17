a = open('my_second.txt',mode = 'r')

print(a)


no_of_lines = 0
no_of_words = 0
no_of_chars = 0

for line in a:
    no_of_lines += 1
    
    line2 = line.strip('\n')

     
    no_of_chars += len(line2)

    list1 = line2.split()

    no_of_words += len(list1)


a.close()



print("no of lines = ",no_of_lines)
print("no of words = ",no_of_words)
print("no of alphabets = ",no_of_chars)
