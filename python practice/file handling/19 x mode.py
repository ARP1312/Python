a = open('xmodetesting.txt',mode = 'w')

output1 = a.write('Bill gates is the founder of Microsoft')

print(output1)
a.close()




b = open('xmodetesting3', mode = 'x')

output2 = b.write('Kolhapur is great city')

print(output2)

b.close()
