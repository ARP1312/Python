def tree(height):
    width = height * 2 - 1
    stars = 1
    for i in range(1, height + 1):
        print(("*" * stars).center(width))
        stars += 2
    print('*'.center(width))



tree(6)


