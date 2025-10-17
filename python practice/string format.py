a="Welcome to {} world {}".format("COMPUTER","HP ELITEBOOK")                # default
print(a)



b="Welcome to {0} world {1}".format("COMPUTER","HP ELITEBOOK")             # set index no
print(b)



c="Welcome to {1} world {0}".format("COMPUTER","HP ELITEBOOK")             # set index no at any placeholder
print(c)

d="Welcome to {a} world {b}".format(a="COMPUTER",b="HP ELITE BOOK")        # set in varibles
print(d)

e="Welcome to {b} world {a}".format(a="COMPUTER",b="HP ELITE BOOk")           # set in varibles  at any placeholder
print(e)




# pass a no

f="Welcome {} to {} world".format(10,20)                                 # default
print(f)



g="Welcome {0} to {1} world".format(30,40)                               # set index no
print(g)


h="Welcome {1} to {0} world".format(50,60)                                # set index no at any placeholder
print(h)


i="Welcome {a} to {b} world".format(a=70,b=80)                            # set in varibles
print(i)


z=-1
print()




for j in i:
    z+=1
    print(j,"data type =>",type(i[z])," =====>",i[z],"Index no => ",z)                        # find class of all characters using for loop





print()


# set length



k="Welcome {a:10} to {b:10} world".format(a=10,b=20)           # set in placeholder according to varibles
print(k)



l="Welcome {0:10} to {1:10} world".format(30,40)              # set in placeholder according to index no
print(l)
 

m="Welcome {:10} to {:10} world".format(50,60)                 # without assigning a index no or varible in placeholder
print(m)

# ^

n="Welcome {a:^10} to {b:^10} world".format(a=70,b=80)          # using caret in placeholder   
print(n)

n="Welcome{a:^10}to{b:^10}world".format(a=700,b=800)           # using caret measure a space length , assign three digit
print(n)

# <

o="Welcome {a:<10} to {b:<10} world".format(a=10,b=20)          # using less than 
print(o) 

o="Welcome{a:<10}to{b:<10}world".format(a=100,b=200)      # using less than measure a space length, assign three digit
print(o)

# > (default)
p="Welcome {a:>10} to {b:>10} world".format(a=100,b=100)       # using greater than measure space length , assign a three digit
print(p)


# =

q="This is {0:=10} degree tempreature".format(-5)
print(q)


q1="This is {0:=10} degree tempreature".format(-51)
print(q1)


q2="This is {0:=10} degree tempreature".format(1-5)
print(q2)


# +

r="The tempreature is between {:+} and {:+} in kolhapur".format(-1,5)
print(r)



# -


s="The tempreature is between {:-} and {:-} in kolhapur".format(-1,5)
print(s)




# ,   =>  { Use "," to add a comma as a thousand separator}

t="The universe is {:,} years old".format(100000000000)
print(t)



# _   =>     {Use "_" to add a underscore character as a thousand separator}

u="The earth is {:_} years old".format(100000000000)
print(u)


# b   =>   {Use "b" to convert the number into binary format}

v="The binary digit of {0} is {0:b}".format(10)
print(v)


# c =>  convert into corresponding character

w="The correspondance of {0} is {0:c}".format(40)
print(w)



# d =>     Use "d" to convert a number, in this case a binary number, into decimal number format

x="The integer value of ob1010 is {0:d}".format(0b1010)
print(x)


# e     => Use "e" to convert a number into scientific number format (with a lower-case e)

y="This is {:e} scientific formula ".format(5)
print(y)



# E     => Use "E" to convert a number into scientific number format (with a upper-case E)

z="This is {:E} scientific formula ".format(5)
print(z)



#  f    => Use "f" to convert a number into a fixed point number ,default with 6 decimals

a1 = "The price of dollor is {:f} rs".format(82)
print(a1)

#but use a period followed by a number to specify the number of decimals
a2 = "The price of dollor is {:.1f} rs".format(82)     
print(a2)




# F => Use "F" to convert a number into a fixed point number

no1 = float("inf")
no2 = float("nan")

b1 = "The price is {:F} rs and in {:F} dollor".format(no1,no2)
print(b1)



# g => convert into general format


c1 = "convert in general  format = {:g}".format(5.000000e+00)
print(c1)




# G => convert into general format


d1 = "convert in general  format = {:G}".format(5.000000E+00)
print(d1)



# o => convert into octal format

e1 = "convert into octal format  = {:o}".format(10)
print(e1)


# x => Use "x" to convert the number into Hex format lower class

f1 = "The hexa format of {0} is {0:x}".format(255)
print(f1)


# X => Use "X" to convert the number into Hex format upper class

g1 = "The hexa format of {0} is {0:X}".format(255)
print(g1)



# n => use to convert into no format

h1 ="The no format of {0} is {0:n}".format(5.000000e+00)
print(h1)

# % => Use "%" to convert the number into a percentage format:

i1="percentage format of {0} is {0:%}".format(75)
print(i1)

i2="percentage format of {0} is {0:.0%}".format(0.80)
print(i2)








