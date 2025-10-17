import pickle


l = [10,20,30,40]

file = open("mytext.txt","wb")

pickle.dump(l,file)


