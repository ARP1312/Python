import pickle



myfile = open("onedata.pkl",'rb')

l = pickle.load(myfile)

print(l)
