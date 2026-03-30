#if-condition by using comparsion opertors:
#<,>,<=,>=,!=,==
'''a=6
b=8
if a<b:
    print("true")'''

'''a=7
b=3
if a<b:
    print("greater")'''

'''a=8
b=15
if a<=b:
    print("less")'''

'''a=10
b=20
if b>=a:
    print("true")'''

'''a=7
b=11
if a!=b:
    print("not equal")'''

'''a=6
b=6
if a==b:
    print("equal")'''

'''a=6
b=8
if a==b:
    print("equal")'''

'''a="chandhu"
if a=="chandhu":
    print("true")'''

'''a="nandhu"
if a!="chandhu":
    print("true")'''

'''a=int(input("a value"))
b=int(input("b value"))
if a<b:
    print("less")'''

'''name=input("enter the name")
if name=="chandhu":
    print("true")'''

'''a=8
if a>4:
    print("true")'''


'''a=int(input("a value"))
if a>10:
    print("greater")'''



'''a=int(input("a value"))
if a>20:
    print("less")'''


'''a=20
if not a<50:
    print("greater")'''

'''a=["chandhu"]
if not a:
    print("empty list")'''

'''a=[]
if not a:
    print("empty list")'''

#if condition by using membership operators
#in,not in

'''a=2,3,4,5,6,7
if 7 in a:
    print("true")'''

'''a=[10,20,30,40,50]
b=int(input("enter the value"))
if b in a:
    print(b)'''


'''a=["apple","banana","grapes"]
b=input("enter the name")
if b in a:
    print(b)'''
#if-else  condition by using comparsion operators
'''a=9
b=14
if a<b:
    print("less")
else:
    print("true")'''


'''a=15
b=19
if a>b:
    print("less")
else:
    print("true")'''

#if-else condition by using logical operators
'''a=8
b=12
if a<b and b>a:
    print("true")
else:
    print("false")'''

'''a=3
b=6
if a!=b or b==a:
    print("true")
else:
    print("false")'''

#if-else condition operators by using identify operators
'''a=[1,2,3,4,5,6]
if 7 in a:
    print("true")
else:
    print("false")'''


#if-elif condition operators by using comparsion operators
'''a=10
b=20
if a>b:
    print("greater")
elif a<b:
    print("true")'''



'''a=10
b=20
if a<b:
    print("greater")
elif a<b:
    print("true")'''

'''a=10
b=30
if a>b:
    print("greater")
elif a==b:
    print("true")
elif a!=b:
    print("not equal")'''


#if-elif-else
'''a=8
b=14
if a<b:
    print("less")
elif b>a:
    print("greater")'''

'''a=6
b=8
if a>b:
    print("less")
elif b==a:
    print("greater")
else:
    print("true")'''


#multiple-if
'''a=7
b=9
if a<b:
    print("less")
if b>a:
    print("greater")
if a!=b:
    print("not equal")'''


#nested-if
'''a=4
b=8
if a<b:
    print("less")
    if b>a:
        print("greater")'''


'''a=4
b=8
if a>b:
    print("less")
    if b>a:
        print("greater")'''


'''a=4
b=8
if a<b:
    print("less")
    if b>a:
        print("greater") '''




'''a=24
b=38
if a<b:
    print("less")
    if b>a:
        print("greater")
    else:
        print("less")
else:
    print("greater")'''



#guest code
'''name=input("enter your name")
if name=="chandhu":
    print("welcome",name)
else:
    print("welcome guest")'''

#voting
'''age=int(input("enter the age"))
if age>=18:
    print("eligible for vote")
else:
    print("not eligible for vote")'''

'''names=["sai","chandhu","nandhu","sunu","joshna"]
a=input("enter the name").lower()
if a in  names:
    print("welcome",a)
else:
    print("welcome guest")'''





#loops
#for,while,range,break,continue,pass

'''a=[10,20,30,40,50]
for i in a:
    print(i)'''



'''a=[10,20,30,40,50]
for i in a:
    print(i,end=",")'''

'''a=[10,20,30,40,50]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

#tuple
'''b=(11,22,14,40,15)
for i in b:
    print(i)
    print(type(b))
    print(type(i))'''

#set

'''c={10,18,14,44,65}
for i in c:
    print(i)
    print(type(c))
    print(type(i))'''


#dic
'''e={"name":"sunu","year":2026,"month":"5"}
for i in e.items():
    print(i)'''



'''d={"name":"chandhu","year":2026,"month":"2"}
for i in d:
    print(i)
    print(type(d))
    print(type(i))
for i in d.keys():    
    print(i)    
for i in d.values():    
    print(i)
    print(type(d))
    print(type(i))      
for i in d.items():
    print(i)
    print(type(d))
    print(type(i))'''


'''a=[3.8,9.8]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''b=["apple","grapes","orange","pomegrante"]
for i in b:
    print(i)
    print(type(b))
    print(type(i))'''

'''c=[5+8j,7+8j]
for i in c:
    print(i)
    print(type(c))
    print(type(i))'''


'''d=[True,False]
for i in d:
    print(i)
    print(type(d))
    print(type(i))'''

#while loop
'''g=10
while  g<20:
    print(g)'''

'''h=10
while  h>20:
    g=g-1
    print(g)'''

#voting
'''while True:
    age=int(input("enter the age"))
    if age>=18:
        print("eligible for vote")
    else:
        print("not eligible for vote")'''

#guest
'''while True:
    name=input("enter your name")
    if name=="chandhu":
        print("welcome",name)
    else:
        print("welcome guest")'''


#ATM APPLICATION
'''while True:
    account=100000
    pwd=1234
    card=input("insert the card")
    if card=="chandhu":
        print("welcome chandhu....")
        password=int(input("enter the password"))
        if password==pwd:
            option=int(input(choose the option
                                1.balance enq
                                2.withdraw))
            if option==1:
                print("your acc bal is",account)
            elif option==2:
                money=int(input("enter the amount"))
                print(money)
                balance=account-money
                print("rem acc bal is",balance)
        else:
            print("incorrect password")
    else:
        print("invalied  card")'''

#pattern import question

'''n=int(input("enter the value"))
for i in range(1,n+1):
    print("*" *i)'''

'''n=int(input("enter the value"))
for i in range(n):
    print("*" *(n-i))'''


#list compreshension
c=["chandhu","sunu","nandhu"]
#["CHANDHU","SUNU","NANDHU"]
#print(a.upper())
'''b=str(a)
print(b.upper())'''

'''for i in a:
    print(i.upper(),end=",")'''

#syntax
#a=[expr for value in collection/range]
'''c=[i.upper() for  i in c]
print(c)'''

'''c=[1,2,4,6,8,12,13]
#[1,4,16,36,64,144,136]
d=[i*i for i in c]
print(d)
d=[i**2 for i  in c]
print(d)
d=[pow(i,2) for i in c]
print(d)'''
    

'''c=["delhi","hyd","banglore"]
#["delhi","hyd","banglore"]
d=[x.title() for x in c]
print(d)'''


#if usage in list comprehension
'''c=[i for i in range(16) if i%2==0]
print(c)'''

'''c=[i**2 for i in range(16) if i%2==0]
print(c)'''

'''c=["apple","banana","grapes","mango","kiwi","berry"]
d=[i for i in c if "c" in i]
print(d)'''

'''d=[i for i in c if "c" not in i]
print(d)'''

#no-elif usage in list comprehension


#if-elif usage in list comprehension
'''c=[i**2 if i%2==0 else i*5 for i in range(21)]
print(c)'''

#method 1
'''c=[5,2,3,4,5]
d=[6,9,8,7,6]
#[11,11,11,11,11]
c=[c[i]+d[i] for i in range(len(c))]
print(c)'''

#method 2
'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
#[6,6,6,6,6]
c=[a[i]+b[i] for i in range(5)]
print(c)'''

#function
'''def chandhu(a,b):
    print("the sum is",a+b)
    print("the diff is",a-b)
    print("the product is",a*b)

chandhu(1,2)
chandhu(11,12)
chandhu(21,29)'''

'''while True:
    def add():
        a=int(input("a value"))
        b=int(input("b value"))
        print(a+b)
        add()
    add()'''


'''def data():
    fname=input("fnane")
    lname=input("lname")
    print((fname+" "+lname).title())
data() '''


#print/return

'''def sub(a,b):
    print(a-b)
sub(20,5)  '''



#calback function

'''def mul(a,b):
    return(a*b)
print(mul(10,5))'''


#print function

'''def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
add(8,5)'''

#return function

'''def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    return(c)
    return(d)
    return(e)
print(add(18,7))'''



'''def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    #return(c)
    return(d)
    return(e)
print(add(28,6))'''


'''def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    #return(c)
    #return(d)
    return(e)
print(add(15,3))'''


'''for i in range(1,6):
    print("*" * i)'''


'''while True:
    def cal():
        a=int(input("a value"))
        b=int(input("b value"))
        option= int(input(choose the option
                             1.add
                             2.sub
                             3.mul))
        if option==1:
            print(a+b)
        elif option==2:
            print(a-b)
        elif option==3:
            print(a*b)
    cal() '''

                             
'''def add():
    s=a+b
    print(s)
def sub():
    s=a-b
    print(s)
def mul():
    s=a*b
    print(s)
while True:
    a=int(input("a value"))
    b=int(input("b value"))
    option=int(input(option the choose
                         1.add
                         2.sub
                         3.mul))

   if option==1:
       print(a+b)
   elif option==2:
       print(a-b)
   elif option==3:
       print(a*b)
def add()       
def sub()   
def mul() '''



'''def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

while True:
    a = int(input("Enter a value: "))
    b = int(input("Enter b value: "))
    
    option = int(input(Choose the option:
1. Add
2. Sub
3. Mul
4. Exit
))

    if option == 1:
        print("Result:", add(a, b))
    elif option == 2:
        print("Result:", sub(a, b))
    elif option == 3:
        print("Result:", mul(a, b))
    elif option == 4:
        print("Exiting...")
        break
    else:
        print("Invalid option")'''




'''def Grocery(item="ghee",price):
    #non def arg follows def arg
    print("item is %s" %item)
    print("price is %.2f" %price)      
Grocery(500)'''




'''def Grocery(price, item="ghee"):
    print("item is %s" % item)
    print("price is %.2f" % price)

Grocery(500)'''


#* arguments--> * is used to unpack the elements
#without star arguments list
'''a=[2,3,4,5,6]
print(a)'''


# with star arguments
'''b=[12,31,42,51,26]
print(*b)'''

#without star arguments tuples
'''c=(71,23,45,21,78)
print(c)'''

# with star arguments
'''d=(22,131,402,511,216)
print(*d)'''



#without star arguments set
'''e={1,2,4,2,7}
print(e)'''

# with star arguments
'''f={20,131,22,50,2}
print(*f)'''


#without star arguments dictionary
'''g={"year":2026,"month":2}
print(g)'''

# with star arguments
'''h={"year":2026,"month":2}
print(*h)'''


'''i,*j,k=1,2,3,4,5,6,7,8
print(i)
print(*j)
print(k)'''


'''*i,j,k=1,2,3,4,5,6,7,8
print(*i)
print(j)
print(k)'''

'''m="chandhu"
print(m)
print(*m)'''

'''n,o,p="nandhu"
print(n)
print(o)
print(p)'''

'''q,r,s="nan"
print(q)
print(r)
print(s)'''

'''t,*u,v="reshma"
print(t)
print(*u)
print(v)'''


#variable length arguments
'''def sai(*a):
    print(a)
    print(type(a))
sai()
sai(1,2,3,4)
b=[10,9,8,7,6,5]
sai(*b)
c={11,21,67,88,91}
sai(*c)
d={"year":2026,"month":3}
sai(*d)
d={"name":"chandhu","place":"hyd"}
sai(*d)'''

#import sum
'''def nandhu1(*a):
    d=2# creating a variable
    print(a)
    print(type(a))
    for i in a:
        d=d+i
        print(d)
nandhu1()
nandhu1(1,2,3,4,5)
nandhu1(2,1.1,2.3,8.4,2.3)
nandhu1(1,2.1,2.4,7.4,9.3,"joshna")'''


'''def sunu1(*a):
    d=2# creating a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
sunu1()
sunu1(1,2,3,4,5)
sunu1(2,1.1,2.3,8.4,2.3,"reshma")'''


'''def sai1(*a):
    d=2# creating a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
sai1()
sai1(1,2,3,4,5)
sai1(2,1.1,2.3,8.4,2.3,"sundhu",8+6j,True,False)'''


#method 2

'''def sunu1(*a):
    d=2# creating a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) == int or type(i)== float:
            d=d+i
            print(d)
sunu1()
sunu1(1,2,3,4,5)
sunu1(2,1.1,2.3,8.4,2.3,"reshma"'''

'''def sai1(*a):
    d=2# creating a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
sai1()
sai1(1,2,3,4,5)
sai1(2,1.1,2.3,8.4,2.3,"sundhu",8+6j,True,False)'''


#splibill()important problem
'''while True:
    def splitbill():
        a=int(input("enter the total no.of friends"))
        b=int(input("enter the total amount"))
        c=b//a
        print(" your bill is",c)
    splitbill()'''    
    


'''while True:
    def splitbill():
        a=int(input("enter the total no.of friends"))
        b=int(input("enter the total amount"))
        c=b//a
        print("perhead bill is {}".format(c))
        print(f"perhead bill is {c}")
    splitbill() '''




'''while True:
    def splitbill():
        a=int(input("enter the total no.of friends"))
        b=int(input("enter the total amount"))
        print("perhead bill is {}".format(b//a))
        print(f"perhead bill is {b//a}")
    splitbill()'''


#keyword and  position arguments
'''def Nandhu(id,name,mailid):
    id=10
    name="chandamma"
    mailid="chandhu@gmail.com"
    print(id,name,mailid)
Nandhu(id="id",name="name",mailid="mailid")'''

'''def  Details(id,name,mailid):
     print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")
Details(id=10,name="sai",mailid="s@gmail.com")
Details(60,"sunu","s@gmail.com")
Details("r@gmail,com",70,"reshma")
Details(name="joshna",mailid="j@gmail.com",id=25)'''

#default arguments
'''def Grocery(item,price):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery("sugar",150)'''    

'''def Grocery(item="roti",price=2000):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery()'''

                         
'''def Grocery(item="roti",price=200):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery("chicken biriyani")'''


'''def Grocery(item="roti",price): # non def arg follow def arg
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery(200)'''



    
#eval()
'''while True:
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)'''


'''while True:
    a=float(input("a value"))
    b=float(input("b value"))
    print(a+b)'''

'''while True:
    a=str(input("data1"))
    b=str(input("data2"))
    print(a+b)'''


'''while True:  # passing the string given to '' cottension ''
    a=eval(input("a value"))
    b=eval(input("b value"))
    print(a+b)'''

#zip() -we can combine multiple collection into one collection
#into one collection
'''a=[10,20,30,40,50]
names=["sai","chandhu","badal","joshna","nandhu"]
print(a+names)


b=zip(a,names)
print(b)

c=list(zip(a,names))
print(c)


c=tuple(zip(a,names))
print(c)
            

c=set(zip(a,names))
print(c)

c=dict(zip(a,names))
print(c)'''

#enumerate()-we can give counter to the collection
'''names=["reshma","prasanthi","sudha","haripriya","harika"]
for i in range(len(names)):
    print(i)'''

'''names=["reshma","prasanthi","sudha","haripriya","harika"]
for i in range(len(names)):
    print(i,names[i])'''

'''names=["reshma","haripriya","nandhu","likki","harika"]    
b=dict(enumerate(names,100))
print(b)

b=set(enumerate(names,100))
print(b)


b=tuple(enumerate(names,100))
print(b)


b=list(enumerate(names,100))
print(b)'''

#annonymous function (names functions) are name less function we key create lambda annoymous
#write a function to calculate 2*x+5 where x=5
#import sum
'''def f(x):
    print(2*x+5)
f(5)'''

'''def f():
    x=int(input())
    print(2*x+5)
f()  '''



#syntax
#a=lambda arg:expr

'''a=lambda x:2*x+5
print(a(5))'''


'''a=int(input())
b=lambda x:2*x+5
print(b(a))'''


'''a,b=input("enter the names").split(",")
#a,b=[x For x in input ("enter the names").split(",")]
c=lambda a,b:(a+" "+b).title()
print(c(a,b))'''



#kwargs(**)
'''def Details(**a):
    print(a)
    print(type(a))
Details()    
d={"idnos":[10,20,30],"names":["sai","nandhu","syam"],
   "status":["p","a","p"]}
Details(**d)'''   



#method 1
'''def Details(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a[i])
    for i in a.values():
        print(i)
    for i in a:
        print(i,a[i])
    for i in a.items():
        print(i)
Details()    
d={"idnos":[10,20,30],"names":["sai","nandhu","syam"],
   "status":["p","a","p"]}
Details(**d) '''



#method 1
'''def Details(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a:
        print(a[i])
Details()    
d={"idnos":[10,20,30],"names":["sai","nandhu","syam"],
   "status":["p","a","p"]}
Details(**d)'''





  
#method2
'''def Details(**a):
    print(a)
    print(type(a))
    for i in a.keys():
        print(i)
Details()    
d={"idnos":[10,20,30],"names":["sai","nandhu","syam"],
   "status":["p","a","p"]}
Details(**d)'''



#both * and ** usage
#method1
'''def final(*a,**b):
    d=3# creating a variable
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        if type (i) in (int,float):
           d=d+i
           print(d)
    for i,j in b.items():
        print("keys is",i)
        print("value is",j)
final()    
data=(1,2,3.4,5.6,"nandhu",8+9j,True,False)
final(*data)
details={"names":["sai","chandhu","nandhu"],
         "marks":[60,70,90]}
final(**details)         
final(*data,**details)'''


#method 2
'''def final(*a,**b):
    d=3# creating a variable
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        if type (i) in (int,float):
           d=d+i
           print(d)
    for i,j in b.items():
        print("keys is",i)
        print("value is",j)
final()    
data=(1,2,3.4,5.6,"nandhu",8+9j,True,False)
final(*data)
details={"names":["sai","chandhu","nandhu"],
         "marks":[60,70,90]}
final(*data,**details)'''




#railway ticket
'''while True:
    ticket=1000
    gender=input("enter the gender")
    age=int(input("enter the age"))
    if gender=="m":
        if age>=60:
            print("senior citizen")
            ticket=ticket-30/100*ticket
            print(ticket)
        elif age<60:
            print("normal citizen")
            print(ticket)
    elif gender=="f":
        if age>=60:
            print("senior citizen")
            ticket=ticket-50/100*ticket
            print(ticket)
        elif age<60:
            print("normal citizen")
            ticket=ticket-30/100*ticket
            print(ticket)'''



#generators

'''a=[i**2 for i in range(16)]
print(a)
print(type(a))'''


#generators
#ex1
''''a=(i**2 for i in range(21))
print(*a)
print(type(a))'''




'''a=(i**2 for i in range(21))
#print(list(a))
#print(set(a))
print(tuple(a))
print(type(a))'''


#ex2 single time values


'''a,b=[int(x) for x in input("enter the values").split(',')]
def check(a,b):
    while a<b:
        #yield a
        a=a+1
        yield a
print(*check(a,b)) '''


'''a,b=[int(x) for x in input("enter the values").split(',')]
def check(a,b):
    while a<b:
        yield a
        a=a+1
        #yield a
print(*check(a,b)) '''   






#ex3 multiple time values
'''a,b=[int(x) for x in input("enter the values").split(',')]
def check(a,b):
    while a<b:
        yield a
        a=a+1
        yield a
print(*check(a,b)) '''   



#return
#ex1
'''a,b=[int(x) for x in input("enter the values").split(',')]
def check(a,b):
    while a<b:
        a=a+1
        return a
print(check(a,b))'''



#ex2
'''a,b=[int(x) for x in input("enter the values").split(',')]
def check(a,b):
    while a<b:
        a=a+1
        #return a
    return a    
print(check(a,b))'''

#return v/s yield

#return
'''def mygen():
    #return "python"
    #return "java"
    return "html"
print(*mygen())'''

'''def mygen():
    #return "python"
    #return "java"
    #return "html"
    return "python","java","html"
print(*mygen())'''






#yield
'''def mygen():
    yield "hyd"
    yield "bangl"
    yield "pune"
print(*mygen()) 

#next()
d=mygen()
print(next(d))
print(next(d))
print(next(d))'''      


#print,len,min,max,sum,type,range,input

#fromkeys()
'''a="codegnan"
print(a)
print(list(a))
print(tuple(a))
print(set(a))
#print(dict(a))

b=dict.fromkeys(a)
print(b)



b=dict.fromkeys(a,"nandhu")
print(b)


b["d"]="codegnan"
print(b)'''



#palindrome Number
'''num=input("Enter number:")
if num == num[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")'''
#fibonacci series Program
'''n=int(input("Enter terms:"))
a,b=0,1
for i in range(n):
      print(a,end="")
      a,b=b,a+b'''



#factorial of number
'''num=int(input("Enter number:"))
fact = 1
for i in range(1,num+1):
    fact*=i
print("factorial:",fact)'''    

#number programs
'''num=int(input("Enter number:"))
if num%2==0:
    print("Even")
else:
    print("odd")'''

#print even no 1 to 25
'''for i in range(1,25):
    if i%2==0:
        print(i,end=" ")'''
#reverse star pattern
'''rows=4
for i in range(rows,0,-1):
    for j in range(i):
        print("*",end="")
    print()  '''  

#number pattern
'''rows = 4
for i in  range(1,rows+1):
    for j in range(1,i+1):
        print(j,end="")
    print() '''   

#
'''for i in range(1,4):
    print(i)'''


'''for i in range(1,4):
    print(i,end=".")'''


#
'''for i in range(5):
    print("*",end="")'''

#
'''n=int(input("enter number of rows:"))
for i in range(n):
    print("*")'''
#solid rectangle
'''for i in range(5):
    print("******")'''

#hollow rectangle
'''n=4
for i in range(n):
    for j in range(n):
        if i == 0:
           print("*",end="")
        else:
            print(" ",end=" ")'''



#code prakash:
#python series:

#day 24    

#recursion:recursion is a function calling itself.
'''def count_down(n):
    if n == 0:
        return
    print(n)
    count_down(n-1)
count_down(3)   '''

#day 23
#Nested loop : A loop inside another loop is known as nested loop
'''for place in range(1,4):
    print("place",place)
    for chapati in range(1,3):
        print("chapati",chapati)'''
#day 25
#try & expect
'''try:
    a=int(input())
    b=int(input())
    print(a/b)
except:
    print("Error occured! please enter valid input")'''













    


















