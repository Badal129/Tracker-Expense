Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#dic{}
a={"name":"chandhu","year":2026,"month":2026}
print(a)
{'name': 'chandhu', 'year': 2026, 'month': 2026}
b={"name":"nandhu","year":2026,"month":2}
print(b)
{'name': 'nandhu', 'year': 2026, 'month': 2}
type(b)
<class 'dict'>
#method{}
#keys()
a={"year":2026,"month":2,"time":9}
a.keys()
dict_keys(['year', 'month', 'time'])
#values()
a.values()
dict_values([2026, 2, 9])
#items()
a.items()
dict_items([('year', 2026), ('month', 2), ('time', 9)])
#update()
a={"year":2026,"month":"feb","date":12}
a.update({"time":9})
a
{'year': 2026, 'month': 'feb', 'date': 12, 'time': 9}
a.update({"name":"sai","course":"ai"})
a
{'year': 2026, 'month': 'feb', 'date': 12, 'time': 9, 'name': 'sai', 'course': 'ai'}
#setdefault()
c={"course":"machine learning","institute":"codegnan"}
a.setdefault("month":"feb")
SyntaxError: invalid syntax
a.setdefault("month","feb")
'feb'
a
{'year': 2026, 'month': 'feb', 'date': 12, 'time': 9, 'name': 'sai', 'course': 'ai'}
#setdefault()
d={"course":"data science","institute":"codegnan")
SyntaxError: closing parenthesis ')' does not match opening parenthesis '{'
KeyboardInterrupt
d={"course":"data science","institute":"codegnan"}
d.setdefault("month","feb")
'feb'
>>> d
{'course': 'data science', 'institute': 'codegnan', 'month': 'feb'}
>>> d.pop("course")
'data science'
>>> d
{'institute': 'codegnan', 'month': 'feb'}
>>> d.popitem()
('month', 'feb')
>>> d
{'institute': 'codegnan'}
>>> d={"code":"program","year":2027,"month":6}
>>> d.copy()
{'code': 'program', 'year': 2027, 'month': 6}
>>> d.get("code")
'program'
>>> len(d)
3
>>> #example1
>>> e=[9,1,5,2,8,4,6,3,7,0]
>>> #[7,6,4,3,0,9,8,5,2,1]
>>> d1=d[0:5]
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    d1=d[0:5]
TypeError: unhashable type: 'slice'
>>> e=[9,1,5,2,8,4,6,3,7,0]
... #[7,6,4,3,0,9,8,5,2,1]
... e1=e[0:5]
SyntaxError: multiple statements found while compiling a single statement
>>> f[9,1,5,2,8,4,6,3,7,0]
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    f[9,1,5,2,8,4,6,3,7,0]
NameError: name 'f' is not defined
>>> d=[9,1,5,2,8,4,6,3,7,0]
>>> #[7,6,4,3,0,9,8,5,2,1]
>>> d1=d[0:5]
>>> d1
[9, 1, 5, 2, 8]
>>> d2=d[5:10]
>>> d2
[4, 6, 3, 7, 0]
d1.sort()
d1
[1, 2, 5, 8, 9]
d2.sort()
d2
[0, 3, 4, 6, 7]
d1.reverse()
d1
[9, 8, 5, 2, 1]
