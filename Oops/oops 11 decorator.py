def my_first_decorator(hello1):

    def wrapping():
        print("before the function")
        hello1()
        print("after the print")


    return wrapping







@my_first_decorator
def hello():
    print("this is is the decorator")



hello()




print("-------------------------------------")




#  function decorator with arguments

def main_deco(func):
    func()
    def wraper(*marks,**subjects):
        func()
        print(marks)
        print(subjects)


        total = sum(marks)
        avg = total / len(marks)
        print(f"Average marks = {avg}")

        for b, c in subjects.items():

            print(f"{b} = {c}")



    return wraper






@main_deco
def sub(*args,**kwargs):

    print("empty1 = ",args)
    print("empty2 = ",kwargs)
    print("the program is start")






sub(90,91,92,physics="tony stark", chemistry = "banner", maths = "lucy")





print("=========================================================")



# decorator with arguments

def repeat(num):                              # decorator factory
    def decorator(func):                      # decorator function with name decorator
        def wrapper():
            for a in range(num):
                func()                         # target function need to decorate



        return wrapper

    return  decorator




@repeat(3)
def decorator_argument():
    print("hello")



decorator_argument()

print("----------------------------------")





# class decorators





def add_class(cls):
    cls.new1 = "amazing world"
    return cls


@add_class
class Myclass:
    pass



print(Myclass.new1)



