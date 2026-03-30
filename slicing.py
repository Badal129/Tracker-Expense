Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #slicing
>>> a="codegnan"
>>> a[0]+a[1]+a[2]+a[3]
'code'
>>> a[0:3]
'cod'
>>> a[0:4]
'code'
>>> a[4:8]
'gnan'
>>> a[:4]
'code'
>>> a[4:]
'gnan'
>>> a="codegnan it solution"
>>> a[:4]
'code'
>>> a[:8]
'codegnan'
>>> a[8:]
' it solution'
>>> a[4:8]
'gnan'
>>> a[9:11]
'it'
>>> a[12:20]
'solution'
>>> a="work hard until you succeed"
>>> a[16:19]
'you'
>>> a[20:26]
'succee'
>>> a[20:27]
'succeed'
>>> a[9:13]
' unt'
>>> a[9:15]
' until'
>>> a[:4]
'work'
a[5:9]
'hard'
#negative slicing
a="python full stack"
a[-17:12]
'python full '
a[-17]
'p'
b="python fullstack course"
b[-17]+[-16]+[-15]+a[-14]+a[13]+a[-12]
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    b[-17]+[-16]+[-15]+a[-14]+a[13]+a[-12]
TypeError: can only concatenate str (not "list") to str
b[-17]+b[-16]+b[-15]+b[-14]+b[-13]+b[-12]
' fulls'
b[-23:-17]
'python'
b[-16:-7]
'fullstack'
b[-6:]
'course'
c="this is last class"
c[-18:-15]
'thi'
c[-18:-14]
'this'
c[-10:-5]
'last '
c[-4:-0}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
c[-4:-0]
''
c[-4:-1]
'las'
d="this is the last class"
d[-10:-5]
'last '
d[-5:]
'class'
d[-22:-18]
'this'
#striding
a="machine learning"
a[::]
'machine learning'
a[::1]
'machine learning'
a[::2]
'mcielann'
a="data science"
a[::2]
'dt cec'
b="chandhu and nandhu my bestfriend"
b[::4]
'cdanhysi'
c="cloud computing"
c[::5]
'c u'
c[::3]
'cucpi'
c[::7]
'cog'
c[2:]
'oud computing'
c[:8]
'cloud co'
c[5:9]
' com'
c[3:11]
'ud compu'
d="python course"
d[1:7:2]
'yhn'
e="reshma developer"
e[1:6:4]
'ea'
