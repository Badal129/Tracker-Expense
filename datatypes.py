Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
a=8
type(a)
<class 'int'>
b=9.8
type(b)
<class 'float'>
c='chandhu'
type(c)
<class 'str'>
d="nandhu"
type(d)
<class 'str'>
e='''sunu'''
type(e)
<class 'str'>
f=7+8j
type(f)
<class 'complex'>
g=8j+5
type(g)
<class 'complex'>
h=8j
type(h)
<class 'complex'>
g=True
type(g)
<class 'bool'>
h=False
type(h)
<class 'bool'>
#str
str(3)
'3'
>>> str(7.8)
'7.8'
>>> str("chandhu")
'chandhu'
>>> str(5+8j)
'(5+8j)'
>>> str(True)
'True'
>>> str(False)
'False'
>>> #complex
>>> complex(6)
(6+0j)
>>> complex(8.7)
(8.7+0j)
>>> complex(4+8j)
(4+8j)
>>> comple(True)
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    comple(True)
NameError: name 'comple' is not defined. Did you mean: 'compile'?
>>> complex(True)
(1+0j)
>>> complex(False)
0j
>>> #Bool
>>> bool(7)
True
>>> bool(7.8)
True
>>> bool("reshma")
True
>>> bool(6+5j)
True
>>> bool(True)
True
>>> bool(False)
False
