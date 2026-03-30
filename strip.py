Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #strip()
>>> #rstrip()
>>> #lstrip()
>>> a="   python  "
>>> a.strip()
'python'
>>> a.lstrip()
'python  '
>>> a.rstrip()
'   python'
>>> #split()
>>> a="python java html"
>>> a.split()
['python', 'java', 'html']
>>> b="i am learning coding"
>>> b.split()
['i', 'am', 'learning', 'coding']
>>> c="nandhu I love you"
>>> c.split()
['nandhu', 'I', 'love', 'you']
>>> d="hardwork is never failure in society"
>>> d.split()
['hardwork', 'is', 'never', 'failure', 'in', 'society']
>>> #join()
>>> a="dsa","python","html","css"
>>> "".join(a)
'dsapythonhtmlcss'
>>> " ".join(a)
'dsa python html css'
>>> "k".join(a)
'dsakpythonkhtmlkcss'
>>> #concatenation()
>>> a="python"
>>> b="course"
>>> print(a+b)
pythoncourse
>>> fname="nandhu"
>>> lname="sai"
>>> print(fname+lname)
nandhusai
print(fname+" "+lname)
nandhu sai
print(fname.title()+" "+lname.title())
Nandhu Sai
print(fname+" "+lname) .title())
SyntaxError: unmatched ')'
print(fname+" "+lname).title())
SyntaxError: unmatched ')'
SyntaxError: unmatched ')'
SyntaxError: invalid syntax
#formating()
a=7
b=9
print(a+b)
16
print("the sum is",a+b)
the sum is 16
a="nandhu"
b="sai"
print("full name is",a+b)
full name is nandhusai
print("the sum is,a+b")
the sum is,a+b
#format method()
a="sai"
b="joshna"
print("hello {}{}".format(a,b))
hello saijoshna
print("hello {} {}".format(a,b))
hello sai joshna
print("hello {} hello {}".format(a,b))
hello sai hello joshna
#fstring()
a="joshna"
b="sudha"
print(f"hello {a} {b}")
hello joshna sudha
print(f"hello {a} {b}")
hello joshna sudha
print(f"hello {a} hii {b}")
hello joshna hii sudha
a=3
b=5
c=a+b
print("the sum is {}".format(c))
the sum is 8
print("the sum is {}".format(a+b))
the sum is 8
print(f"the sum is {c}")
the sum is 8
print(f"the sum is a {a+b}")
the sum is a 8
#list()
#list()
#list[]
a=[3,4.5,"sunu",7+6j,True,False]
print(a)
[3, 4.5, 'sunu', (7+6j), True, False]
type(a)
<class 'list'>
b=7
type(b)
<class 'int'>
type(c)
<class 'int'>
c=[7]
type(c)
<class 'list'>
a=["python","java","c","c++"]
#append()
a.append("ds")
a
['python', 'java', 'c', 'c++', 'ds']
a.append("ml","ai")
Traceback (most recent call last):
  File "<pyshell#76>", line 1, in <module>
    a.append("ml","ai")
TypeError: list.append() takes exactly one argument (2 given)
a.append(["ml","a"])
a
['python', 'java', 'c', 'c++', 'ds', ['ml', 'a']]
#extend()
a=["ml","ds","c"]
a.
SyntaxError: invalid syntax
a
['ml', 'ds', 'c']
a.append("ds")
a
['ml', 'ds', 'c', 'ds']
d=["html","css","java","dsa"]
d.append("al")
d
['html', 'css', 'java', 'dsa', 'al']
d.append(["sai","anu"])
d
['html', 'css', 'java', 'dsa', 'al', ['sai', 'anu']]
d.extend(["joshna","reshma"])
d
['html', 'css', 'java', 'dsa', 'al', ['sai', 'anu'], 'joshna', 'reshma']
#insert()
d=["potato","ladyfinger","tomato"]
d
['potato', 'ladyfinger', 'tomato']
d.insert(1,"carrot")
d
['potato', 'carrot', 'ladyfinger', 'tomato']
d.insert(3,"apple")
d
['potato', 'carrot', 'ladyfinger', 'apple', 'tomato']
d.copy()
['potato', 'carrot', 'ladyfinger', 'apple', 'tomato']
#sort()
e=[8,5,7,3,8,25,90]
e.sort()
e
[3, 5, 7, 8, 8, 25, 90]
f=["vizag","hyderabad","banglore","chennai"]
f.sort()
f
['banglore', 'chennai', 'hyderabad', 'vizag']
#reverse()
g=["ds","ml","ai","c"]
g.reverse()
g
['c', 'ai', 'ml', 'ds']
h=[7,9,10,15,87]
h.reverse()
h
[87, 15, 10, 9, 7]
i=["delhi","mumbai","hyderabad"]
i.pop()
'hyderabad'
i
['delhi', 'mumbai']
a.pop(1)
'ds'
i
['delhi', 'mumbai']
j=["c","java","python"]
j.index("java")
1
j.clear()
j
[]
#len()
k=["hii","i","love","you"]
len(k)
4
l="hii"
len(l)
3
m=["hii"]
len(m)
1
