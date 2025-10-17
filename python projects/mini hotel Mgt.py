from typing import final


def menu_card():
    i = 1
    final = ''
    for a in menu:

        print(i, '\b]', a, " = ", menu[a], "Rs")
        i += 1
        final += (a + ", ")

    return final



# define menus


menu = {
    'PIZZA':40,
    'PASTA':50,
    'BURGER':60,
    'SALAD':30,
    'COFFE':20
}





print("Welcome to Fast Food Caffe")
print("_______________________________")





print("Menu Card")

option = menu_card()



item1 = input("Enter the name of item you want to order = ")



order_total = 0


def decide1():
    if item1 in menu:
        d1 = "match"
        return d1

    else:
        d2 = "unmatch"
        return  d2




if item1 in menu or item1.lower() in [x.lower() for x in menu]:



    if "match" == decide1():
        order_total += menu[item1]
        print(f"Your item {item1} has been add your order")

    else:
        item1 = item1.upper()
        order_total += menu[item1]
        print(f"Your item {item1.lower()} has been add your order")




else:
    print(f"Please order from this list => {option}")
    print(f"{item1} is not available yet.")














print("--------------------------------------------------------------------")
another_order = input("Do you want to add another item? (Yes/No) = ")


def decide2():
    if item2 in menu:
        d1 = "match2"
        return d1

    else:
        d2 = "unmatch2"
        return  d2






if another_order == 'Yes' or another_order == "yes" or another_order == "YES":

    item2 = input("Enter the name of second item = ")


    if item2 in menu or item2.lower() in [y.lower() for y in menu]:



        if "match2" == decide2():
            order_total += menu[item2]
            print(f"Item {item2} has been added to order.")

        else:
            item2 = item2.upper()
            order_total += menu[item2]
            print(f"Your item {item2.lower()} has been add your order")





    else:
        print(f"Ordered item {item2} is not available")




print("====================================================")
print(f"The total amount of items to pay = {order_total}")





