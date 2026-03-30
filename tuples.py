Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #tuple() properties immutable
>>> a=(4,7.3,"chandhu",True,False)
>>> type(a)
<class 'tuple'>
>>> print(a)
(4, 7.3, 'chandhu', True, False)
>>> type(a)
<class 'tuple'>
>>> #method
>>> #1.index()
>>> a.index("python)
...         
SyntaxError: unterminated string literal (detected at line 1)
>>> a.index("python")
...         
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    a.index("python")
ValueError: tuple.index(x): x not in tuple
>>> a.index("chandhu")
...         
2
>>> a.index(7.3)
...         
1
>>> a.index(False)
...         
4
>>> a.count(4)
...         
1
>>> len(True)
...         
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    len(True)
TypeError: object of type 'bool' has no len()
>>> len(a)
...         
5
#set{}
        
a={7,90.9,"nandhu",False,True}
        
print(a)
        
{False, True, 7, 90.9, 'nandhu'}
#set propeeties semimmutable{}
        
b={8,6.7,"reshma",True,False}
        
print(b)
        
{False, True, 'reshma', 6.7, 8}
c={8,9,4.5,9,10,9.8}
        
print(c)
        
{4.5, 8, 9.8, 10, 9}
type(b)
        
<class 'set'>
type(c)
        
<class 'set'>
#method
        
d={7,9,8,10,11,18,20}
        
#add{}
        
d.add(25}
        
SyntaxError: closing parenthesis '}' does not match opening parenthesis '('
d.add{25}
        
SyntaxError: invalid syntax
e={1,2,3,4,5}
        
#add
        
e.add{7}
        
SyntaxError: invalid syntax
e
        
{1, 2, 3, 4, 5}
#issubbset()
        
#issubset{}
        
a=(6,9,10,11,12,13)
        
b=(8,10,11,13,14)
        
a.issubset(b)
        
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    a.issubset(b)
AttributeError: 'tuple' object has no attribute 'issubset'
a

c=(1,2,3,4,5,6,7)
        
d=(5,6,7)
        
a.issubset(b)
        
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    a.issubset(b)
AttributeError: 'tuple' object has no attribute 'issubset'
c.issubset(d)
        
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    c.issubset(d)
AttributeError: 'tuple' object has no attribute 'issubset'
#issubset()
        
i={1,2,3,4,5,6,7}
        
j={5,6,7}
        
i.issubset(j)
        
False
j.issubset(i)
        
True
#issuperset()
        
k={11,12,13,14,15}
        
l={16,18,19}
        
k.issuperset(l)
        
False
l.issuperset(k)
        
False
#uinion()
        
m={11,12,13,14,15}
        
n={16,17,18,19,20}
        
m.union()
        
{11, 12, 13, 14, 15}
m.union
        
<built-in method union of set object at 0x000001922561E880>
m.union(n)
        
{11, 12, 13, 14, 15, 16, 17, 18, 19, 20}
#ex union()
        
o={21,22,23,24,25,26}
        
p={26,27,28,29,30}
        
o.union
        
<built-in method union of set object at 0x000001922514DB60>
o.union(p)
        
{21, 22, 23, 24, 25, 26, 27, 28, 29, 30}
#intersection()
        
q={1,2,3,4,5,6,7,8,9}
        
r={6,8,9}
        
q.intersection(r)
        
{8, 9, 6}
r.intersection(q)
        
{8, 9, 6}
#update()
        
s={1,2,3,4,5,6,7,8,9}
        
t={10,11,12,13,14,15}
        
s.update()
        
s.update(t)
        
s
        
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15}
#ex update()
        
u={11,12,13,15,17,19}
        
v={21,22,24,26,28}
        
u.update(v)
        
u
        
{11, 12, 13, 15, 17, 19, 21, 22, 24, 26, 28}
#ex update()
        
w={21,22,23,24,25,26,27,28}
        
x={25,26,27,28}
        
w.update(x)
        
w
        
{21, 22, 23, 24, 25, 26, 27, 28}
#intersection_update()
        
y={1,2,3,4,5,6,7}
        
z={5,6,7}
        
y.intersection_update(z)
        
y
        
{5, 6, 7}
z.intersection_update(y)
        
z
        
{5, 6, 7}
# symmetric_different()
        
e={1,2,3,4,,5,6,7,9}
        
SyntaxError: invalid syntax
e={1,2,3,4,5,6,7,8}
        
f={12,13,19,21,29,41,39,20}
        
e.symmetric_different(f)
        
Traceback (most recent call last):
  File "<pyshell#97>", line 1, in <module>
    e.symmetric_different(f)
AttributeError: 'set' object has no attribute 'symmetric_different'. Did you mean: 'symmetric_difference'?
#symmetric_difference()
        
e={1,2,3,4,5,6,7,8,9}
        
f={22,11,14,12,21,29,31,41,50}
        
e.symmetric_difference(f)
        
{1, 2, 3, 4, 5, 6, 7, 8, 41, 9, 11, 12, 14, 50, 21, 22, 29, 31}
f.symmetric_difference(e)
        
{1, 2, 3, 4, 5, 6, 7, 8, 9, 41, 11, 12, 14, 50, 21, 22, 29, 31}
#difference()
        
m={1,3,5,7,9,10,11,12,13}
        
n={2,3,4,6,8,10,15,16}
        
m.difference(n)
        
{1, 5, 7, 9, 11, 12, 13}
n.difference(m)
        
{2, 4, 6, 8, 15, 16}
# symmetric_difference_update()
        
o={1,2,3,4,5,6,7,8,9}
        
p={4,5,6,7,10,11,12}
        
o.symmetric_difference_update(p)
        
o
        
{1, 2, 3, 8, 9, 10, 11, 12}
p.symmetric_difference_update(o)
        
p
        
{1, 2, 3, 4, 5, 6, 7, 8, 9}
#pop()
        
x={1,2,3,4,5,6,7}
        
x.pop()
        
1
x
        
{2, 3, 4, 5, 6, 7}
x.remove(5)
        
x
        
{2, 3, 4, 6, 7}
x.discard(4)
        
x
        
{2, 3, 6, 7}
#isdisjoint()
        
s={10,20,30,40,50}
        
t={40,50,60,70,80}
        
s.isdisjoint(t)
        
False
s={1,2,3,4,5}
        
t={6,7,8,9}
        
s.isdisjoint(t)
        
True
#clear()
        
c={1,2,3,4,5}
        
c.clear()
        
c
        
set()
d=set()
        
d.add(6)
        
d
        
{6}
#copy()
        
c.add()
        
Traceback (most recent call last):
  File "<pyshell#138>", line 1, in <module>
    c.add()
TypeError: set.add() takes exactly one argument (0 given)
c.copy()
        
set()
d.copy()
        
{6}
