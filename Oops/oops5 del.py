class Student:

    def __init__(self, no):
        self.classNo = no




c1 = Student(50)
print("class no = ",c1.classNo)

del c1


print("class no = ",c1.classNo)