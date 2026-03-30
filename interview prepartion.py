Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> users={}
>>> def userdata():
...     name=input("Enter name")
...     email=input("Enter email")
...     age=input("Enter age")
...     users[name]={"useremail":email,"userage":age}
...     return users
... 
>>> userdata()
Enter namesai
Enter emailsai129@gmail.com
Enter age24
{'sai': {'useremail': 'sai129@gmail.com', 'userage': '24'}}
>>> userdata()
Enter namereshma
Enter emailreshma123@gmail.com
Enter age21
{'sai': {'useremail': 'sai129@gmail.com', 'userage': '24'}, 'reshma': {'useremail': 'reshma123@gmail.com', 'userage': '21'}}
>>> userdata()
Enter namenandhu
Enter emailnandhusai1432@gmail.com
Enter age20
{'sai': {'useremail': 'sai129@gmail.com', 'userage': '24'}, 'reshma': {'useremail': 'reshma123@gmail.com', 'userage': '21'}, 'nandhu': {'useremail': 'nandhusai1432@gmail.com', 'userage': '20'}}
>>> users["sai"]
{'useremail': 'sai129@gmail.com', 'userage': '24'}
>>> users["reshma"]["userage"]
'21'
>>> users
{'sai': {'useremail': 'sai129@gmail.com', 'userage': '24'}, 'reshma': {'useremail': 'reshma123@gmail.com', 'userage': '21'}, 'nandhu': {'useremail': 'nandhusai1432@gmail.com', 'userage': '20'}}
>>> users["reshma"]["userage"]=19
>>> users
{'sai': {'useremail': 'sai129@gmail.com', 'userage': '24'}, 'reshma': {'useremail': 'reshma123@gmail.com', 'userage': 19}, 'nandhu': {'useremail': 'nandhusai1432@gmail.com', 'userage': '20'}}
>>> users.pop("sai")
{'useremail': 'sai129@gmail.com', 'userage': '24'}
>>> users
{'reshma': {'useremail': 'reshma123@gmail.com', 'userage': 19}, 'nandhu': {'useremail': 'nandhusai1432@gmail.com', 'userage': '20'}}
