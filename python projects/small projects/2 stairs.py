# *
# **
# ***


def stairs(row):

    stars = 1
    for i in range(1, row + 1):
        print("*" * stars)
        stars += 1


a = int(input("Enter the no that print rows of stairs = "))
stairs(a)