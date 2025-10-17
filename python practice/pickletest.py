import pickle


l = [10,20,30,40]

newfile = "onedata.pkl"

newvab = open(newfile,'wb')

pickle.dump(l,newvab)

newvab.close()

