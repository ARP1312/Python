
# Numerical datatypes

a=10
print(a,type(a))

b=10.5
print(b,type(b))

c=10+5j
d=20-5j
e=30*5j
f=40/5j
g=5**3j


print(c,type(c))
print(d,type(d))
print(e,type(e))
print(f,type(f))
print(g,type(g))


#sequence data types

g='hello world'
print(g,type(g))

h="Hii world"
print(h,type(h))

i='''

Hello
      my
          name
                is
                     abhishek
                     
'''

print(i,type(i))



#list             (mutable data type)

j=[10,"hello",20.5]

print(j,type(j))


#update a value

k=[10,"hello",20.5]
k[2]=50

print(k,type(k))


#tuple         (immutable data type)

L=(1,20.5,30+5j,[10,"hello",20.5])

print(L,type(L))

print(L[2])                 # print according to index no 
print(L[3],type(L[3]))

#dictionary    (mutable data type)


m={
'first_name' : 'Abhishek',       
'Last_name' : 'pawar'
}


print(m['Last_name'])         #print before change

m['Last_name']='patil'       #change value

print(m['Last_name'])        #print after change
print(m,type(m))

print(m['Last_name'])        #print after change


a1={
        1:"hello",
        2:"world"
    }

print(a1)

print(a1[1])

# set

x={10,20,30.5,10}            

print(x,type(x))


# boolean

k=10
l=20

print(k==10 and l==20,type(k==10 and l==20))
